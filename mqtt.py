"""MQTT client wrapper for ESP32."""

import json

from umqtt.simple import MQTTClient

import secrets

# Configuration from secrets.py
CLIENT_ID = secrets.MQTT_CLIENT_ID
SERVER = secrets.MQTT_BROKER
USER = secrets.MQTT_USER
PASSWORD = secrets.MQTT_PASS

# Absolute topics as strings to avoid auto-prefixing issues
TOPIC_TEMP = "Sensors/Indoor/Temp"
TOPIC_HUM = "Sensors/Indoor/Humidity"

client = None


def connect():
    """Create a client and connect to the MQTT broker."""
    global client
    try:
        client = MQTTClient(CLIENT_ID, SERVER, user=USER, password=PASSWORD)
        client.connect()
        print("-" * 30)
        print(f"Connected to MQTT Broker: {SERVER}")
        print("-" * 30)
        return client
    except Exception as error:
        print(f"MQTT Connection failed: {error}")
        return None


def is_connected():
    """Check if the client is initialized."""
    return client is not None


def publish(topic, data, retain=True):
    """Publish a dictionary as JSON to an absolute topic."""
    global client
    if not is_connected():
        connect()

    try:
        # Convert dict to JSON string for your MariaDB logger
        payload = json.dumps(data)

        # Ensure topic and payload are handled correctly by umqtt
        client.publish(topic, payload, retain)

        # Log without .decode() if topic is already a string
        print(f"Published to {topic}: {payload}")
    except Exception as error:
        print(f"Failed to publish to {topic}: {error}")
        client = None  # Trigger reconnect on next attempt
