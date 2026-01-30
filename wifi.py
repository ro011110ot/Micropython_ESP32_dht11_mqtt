"""Wi-Fi connectivity management for ESP32."""

import time

import network
import ubinascii

import secrets

ssid = secrets.SSID
password = secrets.WIFI_PW

wlan = network.WLAN(network.STA_IF)


def is_connected():
    """Check if Wi-Fi is currently connected."""
    return wlan.isconnected()


def connect():
    """Connect to Wi-Fi if not already connected."""
    if is_connected():
        return True

    wlan.active(True)
    mac = ubinascii.hexlify(wlan.config("mac"), ":").decode()

    print(f"Connecting to SSID: {ssid}...")
    wlan.connect(ssid, password)

    # Wait for connection with timeout
    max_wait = 10
    while max_wait > 0:
        if wlan.isconnected():
            print("-" * 30)
            print("WiFi connected!")
            print(f"IP:   {wlan.ifconfig()[0]}")
            print(f"MAC:  {mac.upper()}")
            print("-" * 30)
            return True
        max_wait -= 1
        time.sleep(1)

    print("WiFi connection failed.")
    return False
