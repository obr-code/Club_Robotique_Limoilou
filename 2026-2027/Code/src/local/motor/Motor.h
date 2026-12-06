#include <CrcLib.h>
#include "local/pin/Pin.h"

#ifndef Motor_h
#define Motor_h

enum Name {
	Bilda_5202_0002_0019,
	Bilda_5202_0002_0100,
};

template <Name N>
class Motor {
	static const int MIN_PW;
	static const int MAX_PW;
	static const bool REVERSIBLE;
	static const uint16_t RPM;
	static const uint16_t VDC;
};

template <>
class Motor<Bilda_5202_0002_0019> {
	static const int MIN_PW = 1000;
	static const int MAX_PW = 2000;
	static const bool REVERSIBLE = true;
	static const uint16_t RPM = 312;
	static const uint16_t VDC = 12;
	PwmPin control;
public:
	Motor(uint8_t control_id)
	: control(PwmPin(control_id, MIN_PW, MAX_PW, REVERSIBLE)) {};

	void SetDutyCycle(int8_t value) {
		control.Set(value);
	};
};

template <>
class Motor<Bilda_5202_0002_0100> {
	static const int MIN_PW = 1000;
	static const int MAX_PW = 2000;
	static const bool REVERSIBLE = true;
	static const uint16_t RPM = 60;
	static const uint16_t VDC = 12;
	PwmPin control;
public:
	Motor(uint8_t control_id)
	: control(PwmPin(control_id, MIN_PW, MAX_PW, REVERSIBLE)) {};

	void SetDutyCycle(int8_t value) {
		control.Set(value);
	};
};


#endif