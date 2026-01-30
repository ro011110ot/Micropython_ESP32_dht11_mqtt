import dht
import machine

sensor = dht.DHT11(machine.Pin(4))  # noqa: F821


def measure():
    sensor.measure()
    temp = sensor.temperature()
    humidity = sensor.humidity()
    return temp, humidity
