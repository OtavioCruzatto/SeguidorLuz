from machine import Pin, ADC, PWM
from time import sleep

ADC_MIN_VALUE = 0
ADC_MAX_VALUE = 65535

SERVO_MOTOR_PWM_PIN = 16
LDR_LEFT_ADC0_PIN = 26
LDR_RIGHT_ADC1_PIN = 27

LDR_RIGHT_MINUS_LEFT_OFFSET = 2575

ldr_left = ADC(Pin(LDR_LEFT_ADC0_PIN))
ldr_right = ADC(Pin(LDR_RIGHT_ADC1_PIN))
servo = PWM(Pin(SERVO_MOTOR_PWM_PIN), freq=50, duty_u16=0)

valor_ldr_left = 0
valor_ldr_right = 0

duty_cicle = 4915

def mapi(i, i_min, i_max, o_min, o_max):
    return (i - i_min)*(o_max - o_min)/(i_max - i_min) + o_min

def media(tamanho):
    ldr_left_media = 0
    ldr_right_media = 0

    for _ in range(tamanho):
        ldr_left_media += ldr_left.read_u16()
        sleep(0.005)
        ldr_right_media += ldr_right.read_u16()
        sleep(0.005)
    
    global valor_ldr_left
    global valor_ldr_right
    valor_ldr_left = int(ldr_left_media / tamanho)
    valor_ldr_right = int(ldr_right_media / tamanho)

try:
    while True:
        media(20)
        diferenca_ldr = valor_ldr_right - valor_ldr_left

        pv = diferenca_ldr - LDR_RIGHT_MINUS_LEFT_OFFSET
        sp = 0
        erro = sp - pv
        kp = 0.25
        mv = kp * erro

        if ( (pv > 1500) or (pv < -500)):
            duty_cicle += mv

        if (duty_cicle < 1966):
            duty_cicle = 1966
        elif (duty_cicle > 7864):
            duty_cicle = 7864
        
        servo.duty_u16(int(duty_cicle))

except KeyboardInterrupt:
    pass
