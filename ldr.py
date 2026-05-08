from machine import Pin, ADC
import math

class LDR:

    ADC_MIN_VALUE = 0
    ADC_MAX_VALUE = 65535

    ADC_REF_VOLTAGE = 3.3
    RESISTOR = 10000

    ANGULAR_COEFFICIENT_A = -1.25
    OFFSET_B = 6.5
    LOG_BASE = 10

    def __init__(self, pin):
        self.pin = pin
        self.ldr = ADC(Pin(self.pin))
        self.lum_ldr_right = self.ADC_MIN_VALUE

    def getLum(self):
        adc_value = self.ldr.read_u16()
        voltage = ((adc_value/float(self.ADC_MAX_VALUE)) * float(self.ADC_REF_VOLTAGE))
        res = (voltage * float(self.RESISTOR)) / (float(self.ADC_REF_VOLTAGE) - voltage)
        self.lum_ldr_right = self.LOG_BASE**(float(self.OFFSET_B) + (float(self.ANGULAR_COEFFICIENT_A) * math.log10(res)))
        return self.lum_ldr_right
