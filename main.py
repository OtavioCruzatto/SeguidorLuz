from machine import Pin
from ldr import LDR
from servo import Servo
import utime

SERVO_MOTOR_PWM_PIN = 16
LDR_LEFT_ADC0_PIN = 26
LDR_RIGHT_ADC1_PIN = 27

LDR_RIGHT_MINUS_LEFT_OFFSET = -140

ldr_left = LDR(pin=LDR_LEFT_ADC0_PIN)
ldr_right = LDR(pin=LDR_RIGHT_ADC1_PIN)
servo_motor = Servo(pin=SERVO_MOTOR_PWM_PIN)

duty_cicle = 0

try:
    while True:
        sp = 0
        
        kp = 0.35

        diferenca_lum_ldr = ldr_right.getLum() - ldr_left.getLum()
        pv = diferenca_lum_ldr - LDR_RIGHT_MINUS_LEFT_OFFSET

        if ( ( pv > 25 ) or ( pv < -25 ) ):
            erro = sp - pv
            mv = kp * erro
            duty_cicle -= mv

        
        
        servo_motor.setDutyCicle(duty_cicle)
        utime.sleep_ms(1)

except KeyboardInterrupt:
    pass
