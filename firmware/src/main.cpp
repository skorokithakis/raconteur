#include <Adafruit_NeoPixel.h>
#include <Arduino.h>
#include <math.h>

namespace {

// Four lights match the 30 per metre test strip; the 60 per metre ring has eight.
constexpr uint16_t LED_COUNT = 4;

// Set when the strip is fitted with its data input at the far end of the
// level bar, so the lowest level lights the physically last LED.
constexpr bool REVERSE_LEDS = true;

constexpr uint32_t FADE_TIME_MILLIS = 150;
// The slower fade is only for the ring going dark after the timeout.
constexpr uint32_t SLEEP_FADE_TIME_MILLIS = 500;
constexpr uint32_t RING_TIMEOUT_MILLIS = 2500;
constexpr uint32_t SWITCH_DEBOUNCE_MILLIS = 30;
constexpr uint32_t BANNER_DELAY_MILLIS = 1000;

// Upper limit for each LED channel, 0-255. Lower it if the ring is too bright.
constexpr uint8_t BRIGHTNESS_CAP = 255;

struct Rgb {
  uint8_t red;
  uint8_t green;
  uint8_t blue;
};

constexpr Rgb ORANGE{0xFF, 0x5C, 0x00};
constexpr Rgb RED{0xFF, 0x00, 0x00};

Adafruit_NeoPixel strip(LED_COUNT, NEOPIXEL_PIN, NEO_GRB + NEO_KHZ800);

float orange_brightness[LED_COUNT] = {};
float red_brightness[LED_COUNT] = {};
uint8_t last_red[LED_COUNT] = {};
uint8_t last_green[LED_COUNT] = {};
uint8_t last_blue[LED_COUNT] = {};

int level = LED_COUNT / 2;
bool muted = false;
bool awake = false;
bool banner_printed = false;

uint32_t last_turn_millis = 0;
uint32_t last_led_update_micros = 0;

uint8_t encoder_state = 0;
// The state read at boot, assuming the dial is resting in a detent then. This
// avoids hard-coding whether the detent reads as both contacts open or closed.
uint8_t encoder_rest_state = 0;
int32_t encoder_accumulator = 0;

// Use 2 for a 30-detent, 15-pulse EC11; the common 20-detent, 20-pulse variant
// has 4 quadrature transitions per detent.
constexpr int32_t ENCODER_TRANSITIONS_PER_DETENT = 4;

bool switch_raw_pressed = false;
bool switch_stable_pressed = false;
uint32_t switch_changed_millis = 0;

// Indexed by (previous state << 2) | new state, with state = (A << 1) | B.
// Bounces sum back to zero, and an invalid two-bit jump discards the partial
// step instead of double-counting. Negate the values if the dial turns the
// wrong way.
const int8_t ENCODER_TRANSITION[16] = {
    0, 1, -1, 0,
    -1, 0, 0, 1,
    1, 0, 0, -1,
    0, -1, 1, 0,
};

float approach(float current, float target, float step) {
  if (current < target) {
    const float next = current + step;
    return next > target ? target : next;
  }
  if (current > target) {
    const float next = current - step;
    return next < target ? target : next;
  }
  return target;
}

// Lines end in a carriage return and a line feed, as Serial.println does,
// because serial terminals such as tio don't return to the first column on a
// line feed alone.
void changeLevel(int direction, uint32_t now_millis) {
  if (muted) {
    Serial.printf("turn %+d ignored, muted\r\n", direction);
    return;
  }
  level += direction;
  if (level < 0) {
    level = 0;
  }
  if (level > static_cast<int>(LED_COUNT)) {
    level = static_cast<int>(LED_COUNT);
  }
  awake = true;
  last_turn_millis = now_millis;
  // The step is printed even when the level is already at a limit, so a turn
  // that changes nothing still shows that the encoder was read.
  Serial.printf("turn %+d, level %d/%d\r\n", direction, level,
                static_cast<int>(LED_COUNT));
}

void pollEncoder(uint32_t now_millis) {
  const uint8_t next_state =
      (digitalRead(ENCODER_A_PIN) << 1) | digitalRead(ENCODER_B_PIN);
  if (next_state == encoder_state) {
    return;
  }
  const int8_t delta = ENCODER_TRANSITION[(encoder_state << 2) | next_state];
  encoder_state = next_state;
  if (delta == 0) {
    encoder_accumulator = 0;
    return;
  }
  encoder_accumulator += delta;

  // Steps are only counted when the encoder settles in a detent, so a reset
  // halfway between detents can't leave the count permanently out of phase.
  // The 30-detent variant also rests on the opposite state, halfway through
  // its cycle.
  const bool at_detent =
      next_state == encoder_rest_state ||
      (ENCODER_TRANSITIONS_PER_DETENT == 2 &&
       next_state == (encoder_rest_state ^ 0b11));
  if (!at_detent) {
    return;
  }
  if (encoder_accumulator > ENCODER_TRANSITIONS_PER_DETENT / 2) {
    changeLevel(1, now_millis);
  } else if (encoder_accumulator < -ENCODER_TRANSITIONS_PER_DETENT / 2) {
    changeLevel(-1, now_millis);
  }
  encoder_accumulator = 0;
}

void toggleMute(uint32_t now_millis) {
  muted = !muted;
  awake = true;
  if (!muted) {
    last_turn_millis = now_millis;
  }
  Serial.println(muted ? "push, muted" : "push, unmuted");
}

void pollSwitch(uint32_t now_millis) {
  const bool pressed = digitalRead(PUSH_SWITCH_PIN) == LOW;
  if (pressed != switch_raw_pressed) {
    switch_raw_pressed = pressed;
    switch_changed_millis = now_millis;
  }
  if (pressed != switch_stable_pressed &&
      now_millis - switch_changed_millis >= SWITCH_DEBOUNCE_MILLIS) {
    switch_stable_pressed = pressed;
    if (switch_stable_pressed) {
      toggleMute(now_millis);
    }
  }
}

void updateLeds(float elapsed_micros) {
  const float scale = BRIGHTNESS_CAP / 255.0f;
  // The ring is only asleep after the timeout, because a turn or a push wakes
  // it. So every fade caused by the knob or the switch uses the fast time, and
  // a turn during the slow fade brings the LEDs back at the fast time.
  const float step =
      elapsed_micros /
      ((awake ? FADE_TIME_MILLIS : SLEEP_FADE_TIME_MILLIS) * 1000.0f);
  bool changed = false;
  for (uint16_t index = 0; index < LED_COUNT; ++index) {
    const bool orange_on =
        awake && !muted && index < static_cast<uint16_t>(level);
    orange_brightness[index] =
        approach(orange_brightness[index], orange_on ? 1.0f : 0.0f, step);
    red_brightness[index] =
        approach(red_brightness[index], muted ? 1.0f : 0.0f, step);

    const uint8_t red = static_cast<uint8_t>(lroundf(
        (ORANGE.red * orange_brightness[index] +
         RED.red * red_brightness[index]) *
        scale));
    const uint8_t green = static_cast<uint8_t>(lroundf(
        (ORANGE.green * orange_brightness[index] +
         RED.green * red_brightness[index]) *
        scale));
    const uint8_t blue = static_cast<uint8_t>(lroundf(
        (ORANGE.blue * orange_brightness[index] +
         RED.blue * red_brightness[index]) *
        scale));

    if (red != last_red[index] || green != last_green[index] ||
        blue != last_blue[index]) {
      last_red[index] = red;
      last_green[index] = green;
      last_blue[index] = blue;
      strip.setPixelColor(REVERSE_LEDS ? LED_COUNT - 1 - index : index, red,
                          green, blue);
      changed = true;
    }
  }
  if (changed) {
    strip.show();
  }
}

}  // namespace

void setup() {
  // The serial log reports every step, push and timeout, so the encoder and
  // switch can be checked without the strip connected. The speed must match
  // monitor_speed in platformio.ini.
  Serial.begin(115200);

  pinMode(ENCODER_A_PIN, INPUT_PULLUP);
  pinMode(ENCODER_B_PIN, INPUT_PULLUP);
  pinMode(PUSH_SWITCH_PIN, INPUT_PULLUP);

  encoder_state =
      (digitalRead(ENCODER_A_PIN) << 1) | digitalRead(ENCODER_B_PIN);
  encoder_rest_state = encoder_state;
  switch_raw_pressed = digitalRead(PUSH_SWITCH_PIN) == LOW;
  switch_stable_pressed = switch_raw_pressed;

  strip.begin();
  strip.clear();
  strip.show();

  last_led_update_micros = micros();
}

void loop() {
  const uint32_t now_millis = millis();

  // The banner waits a second so that a serial monitor that attaches after a
  // reset still shows it. It is printed from the loop, not with a delay in
  // setup, so the inputs are read during that second. The build time shows
  // which build is on the board.
  if (!banner_printed && now_millis >= BANNER_DELAY_MILLIS) {
    banner_printed = true;
    Serial.printf(
        "\r\nraconteur ring test, built %s %s: encoder A %d, B %d, switch %d, "
        "strip %d, level %d/%d\r\n",
        __DATE__, __TIME__, ENCODER_A_PIN, ENCODER_B_PIN, PUSH_SWITCH_PIN,
        NEOPIXEL_PIN, level, static_cast<int>(LED_COUNT));
  }

  pollEncoder(now_millis);
  pollSwitch(now_millis);

  if (awake && !muted &&
      now_millis - last_turn_millis >= RING_TIMEOUT_MILLIS) {
    awake = false;
    Serial.println("ring asleep");
  }

  const uint32_t now_micros = micros();
  const float elapsed_micros = now_micros - last_led_update_micros;
  last_led_update_micros = now_micros;
  updateLeds(elapsed_micros);

  delay(1);
}
