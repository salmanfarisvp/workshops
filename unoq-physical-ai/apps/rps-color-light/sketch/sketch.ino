#include <Arduino_RouterBridge.h>

// RGB LED driven by the microcontroller. The LEDs are active low: LOW = on.
// RGB LED 3 on the UNO Q pinout: LED3_R, LED3_G, LED3_B.
#define RED_PIN   LED3_R
#define GREEN_PIN LED3_G
#define BLUE_PIN  LED3_B

void show(bool red, bool green, bool blue) {
  digitalWrite(RED_PIN,   red   ? LOW : HIGH);
  digitalWrite(GREEN_PIN, green ? LOW : HIGH);
  digitalWrite(BLUE_PIN,  blue  ? LOW : HIGH);
}

// Python calls this over the Bridge: 0 = off, 1 = rock, 2 = paper, 3 = scissors
void set_color(int gesture) {
  if (gesture == 1) {
    show(true, false, false);    // rock: red
  } else if (gesture == 2) {
    show(false, true, false);    // paper: green
  } else if (gesture == 3) {
    show(false, false, true);    // scissors: blue
  } else {
    show(false, false, false);   // nothing: off
  }
}

void setup() {
  pinMode(RED_PIN, OUTPUT);
  pinMode(GREEN_PIN, OUTPUT);
  pinMode(BLUE_PIN, OUTPUT);
  show(false, false, false);     // start with the LED off

  Bridge.begin();
  Bridge.provide_safe("set_color", set_color);
}

void loop() {
  // Nothing here: the sketch only reacts when Python calls set_color
}
