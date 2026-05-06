from machine import Pin, ADC, PWM
import utime

ADC_MIN_VALUE = 0
ADC_MAX_VALUE = 65535

SERVO_MOTOR_PWM_PIN = 16
LDR_LEFT_ADC0_PIN = 26
LDR_RIGHT_ADC1_PIN = 27

LDR_RIGHT_MINUS_LEFT_OFFSET = -15900
LDR_RIGHT_MINUS_LEFT_OFFSET = -14500

ldr_left = ADC(Pin(LDR_LEFT_ADC0_PIN))
ldr_right = ADC(Pin(LDR_RIGHT_ADC1_PIN))
servo = PWM(Pin(SERVO_MOTOR_PWM_PIN), freq=50, duty_u16=0)

valor_ldr_left = 0
valor_ldr_right = 0

duty_cicle = 4915

def media(tamanho):
    ldr_left_media = 0
    ldr_right_media = 0

    for _ in range(tamanho):
        ldr_left_media += ldr_left.read_u16()
        ldr_right_media += ldr_right.read_u16()
    
    global valor_ldr_left
    global valor_ldr_right
    valor_ldr_left = int(ldr_left_media / tamanho)
    valor_ldr_right = int(ldr_right_media / tamanho)

try:
    while True:
        media(20)
        sp = 0
        diferenca_ldr = valor_ldr_right - valor_ldr_left

        pv = diferenca_ldr - LDR_RIGHT_MINUS_LEFT_OFFSET

        """
        if ( pv > 20000 ):
            pv = 20000
        elif ( pv < -20000 ):
            pv = -20000
            """

        if ( pv > 0 ):
            kp = 0.015
        else:
            kp = 0.005

        if ( ( pv > -500 ) and ( pv < 500 ) ):
            pv = 0;
        elif ( ( pv > 500 ) or ( pv < -500 ) ):
            erro = sp - pv
            mv = kp * erro
            duty_cicle += mv
            

        if (duty_cicle < 1966):
            duty_cicle = 1966
        elif (duty_cicle > 7864):
            duty_cicle = 7864
        

        #print(f"valor_ldr_right: {valor_ldr_right}")
        #print(f"valor_ldr_left: {valor_ldr_left}")
        #print(f"diferenca_ldr: {diferenca_ldr}")
        print(f"pv: {pv}")
        #print(f"duty_cicle: {duty_cicle}")
        #print()

        servo.duty_u16(int(duty_cicle))
        utime.sleep_ms(3)

except KeyboardInterrupt:
    pass
