#include <Servo.h>

Servo leftServo;
Servo rightServo;

void setup() {
  Serial.begin(9600);

  leftServo.attach(9);
  rightServo.attach(10);

  leftServo.write(90);
  rightServo.write(90);
}

void loop() {

  if (Serial.available()) {

    char cmd = Serial.read();

    if (cmd == 'F') {

      leftServo.write(80);
      rightServo.write(100);

      Serial.println("FORWARD");
    }

    else if (cmd == 'B') {

      leftServo.write(100);
      rightServo.write(80);

      Serial.println("BACKWARD");
    }

    else if (cmd == 'S') {

      leftServo.write(90);
      rightServo.write(90);

      Serial.println("STOP");
    }
  }
}