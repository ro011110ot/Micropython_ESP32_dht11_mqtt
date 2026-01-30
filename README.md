# ESP32 DHT11 MQTT Logger

A lightweight MicroPython project for ESP32 to monitor indoor climate and sync data to a MariaDB database via MQTT. The
system is designed for high efficiency, measuring and transmitting data in 15-minute intervals.

## Features

- **Accurate Timing:** Uses NTP to synchronize time and trigger measurements at exactly 00, 15, 30, and 45 minutes past
  the hour.
- **Robust Connectivity:** Automatic Wi-Fi and MQTT reconnection logic.
- **Persistent Data:** Uses MQTT `retain` flags to ensure the latest state is available immediately upon subscriber
  startup.
- **JSON Payload:** Sends data in structured JSON format, ready for automated database logging.
- **Optimized for MariaDB:** Designed to work seamlessly with a Python-based MQTT-to-MariaDB logger.

## Project Structure

- `boot.py`: System initialization and CPU frequency scaling.
- `main.py`: Main execution loop with time-based logic.
- `mqtt.py`: MQTT client wrapper and JSON publishing logic.
- `wifi.py`: Wi-Fi connection management.
- `dht11.py`: Driver wrapper for the DHT11 sensor.
- `ntp.py`: NTP time synchronization module.
- `secrets.py`: (Not included) Sensitive credentials (SSID, MQTT credentials).

## Setup

1. **Hardware:**
    - ESP32 Development Board.
    - DHT11 Sensor (connected to GPIO 4 by default).

2. **Backend:**
    - Debian 12 VPS with Mosquitto MQTT Broker and MariaDB.
    - Use `uv` to run the companion `mqtt_to_mariadb.py` logger script.

3. **Deployment:**
    - Install MicroPython on your ESP32.
    - Create a `secrets.py` with your Wi-Fi and MQTT credentials.
    - Upload all `.py` files to the ESP32.

## Usage

Once powered, the ESP32 connects to Wi-Fi, syncs its clock via NTP, and waits for the next 15-minute mark. Data is
published to:

- `Sensors/Indoor/Temp`
- `Sensors/Indoor/Humidity`