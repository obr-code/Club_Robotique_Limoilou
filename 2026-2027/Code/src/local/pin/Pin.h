#include <stdint.h>
#include <Arduino.h>
#include <CrcLib.h>

class DigitalInputPin {
	uint8_t id;
public:
	DigitalInputPin(uint8_t id) : id(id) {
		CrcLib::SetDigitalPinMode(id, INPUT);
	};

	uint8_t Get() {
		return CrcLib::GetDigitalInput(id);
	};
};

class DigitalOutputPin {
	uint8_t id;
public:
	DigitalOutputPin(uint8_t id) : id(id) {
		CrcLib::SetDigitalPinMode(id, OUTPUT);
	};

	void Set(uint8_t value) {
		CrcLib::SetDigitalOutput(id, value);
	};
};

class PwmPin {
	uint8_t id;
public:
	PwmPin(uint8_t id, int maxPulseWidth, int minPulseWidth, bool reverse) : id(id) {
		CrcLib::InitializePwmOutput(id, maxPulseWidth, minPulseWidth, reverse);
	};

	void Set(int8_t value) {
		CrcLib::SetPwmOutput(id, value);
	};
};

class AnalogPin {
	uint8_t id;
public:
	AnalogPin(uint8_t id) : id(id) {};

	unsigned int Get() {
		return CrcLib::GetAnalogInput(id);
	};
};