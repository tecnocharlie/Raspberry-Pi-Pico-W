from picozero import LED, Button
import time

led1 = LED(15)
led2 = LED(14)
led3 = LED(13)
led4 = LED(12)
led5 = LED(11)
led6 = LED(10)
led7 = LED(9)
leds = [led1, led2, led3, led4, led5, led6, led7]

# Configuración del botón en el pin 16
boton = Button(16)

#variable que nos va a controlar los modos de iluminación
modo=0

#definimos una función para que subir un valor la variable modo
#cada vez que pulsemos el pulsador
def al_pulsar():
  global modo
  modo += 1
  if modo > 5:
    modo = 0

boton.when_pressed = al_pulsar

while True:
    
        if modo == 1:
            for led in leds:
                led.on()
            time.sleep(1)
            for led in leds:
                led.off()
            time.sleep(1)
        elif modo == 2:
            for led in leds:
                led.on()
                time.sleep(0.1)
                led.off()            
        elif modo == 3:
            for led in reversed(leds):
                led.on()
                time.sleep(0.1)
                led.off()            
        elif modo == 4:
            for led in leds:
                led.on()
                time.sleep(0.1)
                led.off()
            for led in reversed(leds):
                led.on()
                time.sleep(0.1)
                led.off()
        elif modo == 5:
            led4.on()
            time.sleep(0.1)
            led4.off()
            time.sleep(0.1)

        else:
            for led in leds:
                led.off()
    