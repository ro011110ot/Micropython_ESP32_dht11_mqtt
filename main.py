import time

import ntptime

import dht11
import mqtt
import wifi


def sync_time():
    """Sync system time with NTP."""
    try:
        ntptime.settime()
        print("Time synchronized via NTP")
    except Exception as error:
        print(f"NTP sync failed: {error}")


# Initial setup
if wifi.connect():
    sync_time()
    mqtt.connect()

last_trigger_min = -1

while True:
    try:
        if not wifi.is_connected():
            wifi.connect()
            sync_time()

        now = time.gmtime()
        current_min = now[4]

        # Trigger every 15 minutes (0, 15, 30, 45)
        if current_min in [0, 15, 30, 45] and current_min != last_trigger_min:
            print(f"Measurement trigger: {now[3]:02d}:{current_min:02d}")

            # Read sensor
            temp, hum = dht11.measure()

            # Prepare data objects for MariaDB script
            # Your script uses the last part of the topic for the column name
            temp_payload = {"id": "ESP32-Indoor", "Temp": temp}
            hum_payload = {"id": "ESP32-Indoor", "Humidity": hum}

            # Publish to the fixed absolute topics
            mqtt.publish(mqtt.TOPIC_TEMP, temp_payload, retain=True)
            mqtt.publish(mqtt.TOPIC_HUM, hum_payload, retain=True)

            last_trigger_min = current_min

        time.sleep(30)  # Check every 30 seconds

    except Exception as e:
        print(f"Main loop error: {e}")
        time.sleep(10)
