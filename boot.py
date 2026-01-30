# This file is executed on every boot (including wake-boot from deepsleep)
# import esp
# esp.osdebug(None)
# import webrepl
# webrepl.start()
import machine

# set the CPU frequency to 240 MHz
machine.freq(240000000)
