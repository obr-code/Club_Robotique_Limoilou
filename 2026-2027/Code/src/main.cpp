#include <stdint.h>
#include <CrcLib.h>
#include "local/motor/Motor.h"
#include "local/pin/Pin.h"


Motor MOTEUR1 = Motor<Bilda_5202_0002_0019>(CRC_PWM_1);
Motor MOTEUR2 = Motor<Bilda_5202_0002_0100>(CRC_PWM_2);

const int8_t AVANT = 127;
const int8_t ARRIERE = -128;
const int8_t ARRET = 0;

void setup() {
	Serial.begin(9600);
  	CrcLib::Initialize();
}

void loop() {
	CrcLib::Update();

	// Les deux moteurs tournent SENS-DIRECT
	Serial.println("Deux moteurs : sens 1");

 	MOTEUR1.SetDutyCycle(AVANT);
	MOTEUR2.SetDutyCycle(AVANT);

  	delay(10000);

	// Arrêt des deux moteurs
	Serial.println("Arret des deux moteurs");

	MOTEUR1.SetDutyCycle(ARRET);
	MOTEUR2.SetDutyCycle(ARRET);

	delay(2000);

	// Les deux moteurs tournent SENS-2
	Serial.println("Deux moteurs : SENS-INVERSE");

	MOTEUR1.SetDutyCycle(ARRIERE);
	MOTEUR2.SetDutyCycle(ARRIERE);

	delay(10000);

	// Arrêt des deux moteurs
	Serial.println("Arret des deux moteurs");

	MOTEUR1.SetDutyCycle(ARRET);
	MOTEUR2.SetDutyCycle(ARRET);

	delay(2000);
}

// #include <Arduino.h>
// #include <Servo.h>
// #include "CrcLib.h"

// // put function declarations here:
// int myFunction(int, int);

// // void setup() {
// // 	CrcLib::Initialize();

// //     CrcLib::InitializePwmOutput(CRC_PWM_1);
// //     CrcLib::SetPwmOutput(CRC_PWM_1,127);

// // 	CrcLib::SetDigitalPinMode(CRC_DIG_1, OUTPUT);
// // 	CrcLib::SetDigitalOutput(CRC_DIG_1, HIGH);

// // 	// CrcLib::Initialize();
// // 	// CrcLib::SetDigitalPinMode(CRC_DIG_1, OUTPUT);
// // 	// CrcLib::SetDigitalPinMode(CRC_DIG_2, OUTPUT);
// // 	// CrcLib::SetDigitalPinMode(CRC_DIG_3, OUTPUT);
// // 	// CrcLib::SetDigitalPinMode(CRC_DIG_4, OUTPUT);
// // };

// #include <CrcLib.h>
// #include <Servo.h>

// // Déclaration des deux contrôleurs Victor SPX
// Servo victor1;
// Servo victor2;

// // Sorties CRCduino
// const int MOTEUR1 = CRC_DIG_1;
// const int MOTEUR2 = CRC_DIG_3;

// // Commandes de vitesse
// const int AVANT = 2000;
// const int ARRIERE = 1000;
// const int ARRET = 1500;

// void setup() {

	
//   Serial.begin(9600);

//   // Configuration des deux moteurs
//   victor1.attach(MOTEUR1, 1000, 2000);
//   victor2.attach(MOTEUR2, 1000, 2000);

//   // Arrêt initial
//   victor1.writeMicroseconds(ARRET);
//   victor2.writeMicroseconds(ARRET);

//   delay(3000);
// }


// void loop() {

//   // Les deux moteurs tournent SENS-DIRECT
//   Serial.println("Deux moteurs : sens 1");

//   victor1.writeMicroseconds(AVANT);
//   victor2.writeMicroseconds(AVANT);

//   delay(10000);

//   // Arrêt des deux moteurs
//   Serial.println("Arret des deux moteurs");

//   victor1.writeMicroseconds(ARRET);
//   victor2.writeMicroseconds(ARRET);

//   delay(2000);

//   // Les deux moteurs tournent SENS-2
//   Serial.println("Deux moteurs : SENS-INVERSE");

//   victor1.writeMicroseconds(ARRIERE);
//   victor2.writeMicroseconds(ARRIERE);

//   delay(10000);

//   // Arrêt des deux moteurs
//   Serial.println("Arret des deux moteurs");

//   victor1.writeMicroseconds(ARRET);
//   victor2.writeMicroseconds(ARRET);

//   delay(2000);
// }

// // int count = 0;
// // void loop() {
// // 	CrcLib::Update();

// // 	CrcLib::SetDigitalOutput(CRC_DIG_1, HIGH);
// // 	CrcLib::SetPwmOutput(CRC_PWM_1, 127);

// // 	if ((millis() % 10000) < 5000) {
// // 		CrcLib::SetPwmOutput(CRC_PWM_1, 127);
// // 	} else {
// // 		CrcLib::SetPwmOutput(CRC_PWM_1,-128);
// // 	}

	// CrcLib::SetDigitalOutput(CRC_DIG_1, HIGH);
	// CrcLib::SetDigitalOutput(CRC_DIG_2, HIGH);
	// CrcLib::SetDigitalOutput(CRC_DIG_3, HIGH);
	// CrcLib::SetDigitalOutput(CRC_DIG_4, HIGH);


	// uint8_t _x = CrcLib::ReadAnalogChannel(ANALOG::GACHETTE_L);
	// uint8_t _x = CrcLib::ReadAnalogChannel(ANALOG::GACHETTE_R);

	// uint8_t _x = CrcLib::ReadAnalogChannel(ANALOG::JOYSTICK1_X);
	// uint8_t _x = CrcLib::ReadAnalogChannel(ANALOG::JOYSTICK1_Y);

	// uint8_t _x = CrcLib::ReadAnalogChannel(ANALOG::JOYSTICK2_X);
	// uint8_t _x = CrcLib::ReadAnalogChannel(ANALOG::JOYSTICK2_Y);

	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::ARROW_DOWN);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::ARROW_UP);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::ARROW_LEFT);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::ARROW_RIGHT);

	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::COLORS_DOWN);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::COLORS_UP);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::COLORS_LEFT);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::COLORS_RIGHT);
	
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::HATL);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::HATR);
	
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::L1);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::R1);

	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::SELECT);
	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::START);

	// bool _x = CrcLib::ReadDigitalChannel(BUTTON::LOGO);
// };