from machine import Pin, PWM

class Servo:

    DUTY_CICLE_MIN_VALUE = 1966
    DUTY_CICLE_MAX_VALUE = 7864
    DUTY_CICLE_MEAN_VALUE = (DUTY_CICLE_MAX_VALUE + DUTY_CICLE_MIN_VALUE) / 2

    def __init__(self, pin):
        self.pin = pin
        self.freq = 50
        self.duty_cicle = self.DUTY_CICLE_MEAN_VALUE
        self.servo = PWM(Pin(self.pin), freq=self.freq, duty_u16=int(self.duty_cicle))

    def setDutyCicle(self, duty_cicle):
        
        self.duty_cicle = duty_cicle

        if (self.duty_cicle < self.DUTY_CICLE_MIN_VALUE):
            self.duty_cicle = self.DUTY_CICLE_MIN_VALUE
        elif (self.duty_cicle > self.DUTY_CICLE_MAX_VALUE):
            self.duty_cicle = self.DUTY_CICLE_MAX_VALUE

        self.servo.duty_u16(int(self.duty_cicle))
