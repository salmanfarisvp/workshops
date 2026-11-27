#include <Arduino_RouterBridge.h>

// Python calls this over the Bridge: 1 = LED on, 0 = LED off
void control_led(int state) {
  if (state == 1) {
    digitalWrite(LED_BUILTIN, LOW);   // LED on (active low)
  } else {
    digitalWrite(LED_BUILTIN, HIGH);  // LED off
  }
}

void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
  digitalWrite(LED_BUILTIN, HIGH);    // start with the LED off
  Bridge.begin();
  Bridge.provide_safe("control_led", control_led);
}

void loop() {
  // Nothing here: the sketch only reacts when Python calls control_led
}
