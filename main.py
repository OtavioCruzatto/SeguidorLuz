from machine import Pin
from ldr import LDR
from servo import Servo
from controller import Controller
import utime

SERVO_MOTOR_PWM_PIN = 16
LDR_LEFT_ADC0_PIN = 26
LDR_RIGHT_ADC1_PIN = 27

LDR_RIGHT_MINUS_LEFT_OFFSET = -140

ldr_left = LDR(pin=LDR_LEFT_ADC0_PIN)
ldr_right = LDR(pin=LDR_RIGHT_ADC1_PIN)
servo_motor = Servo(pin=SERVO_MOTOR_PWM_PIN)
controller = Controller(setpoint=0, kp=0.35)

try:
    print("Starting app...")
    while True:
        diferenca_lum_ldr = ldr_right.getLum() - ldr_left.getLum()
        process_value = diferenca_lum_ldr - LDR_RIGHT_MINUS_LEFT_OFFSET
        control_ouptut = controller.compute(process_value=process_value, current_manipulated_variable=servo_motor.duty_cicle)
        servo_motor.setDutyCicle(control_ouptut)
        utime.sleep_ms(1)
except KeyboardInterrupt as e:
    print("Exception occurred...")
