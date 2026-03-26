import paho.mqtt.publish as publish
import json
import time
import Adafruit_DHT
from datetime import datetime

#Sensor
sensor=Adafruit_DHT.DHT11
pin=17
#MQTT
BROKER="test.mosquitto.org"
TOPIC="23mcce02/dht/data"
print("Starting Publisher")

while True:
    humidity, temperature=Adafruit_DHT.read(sensor,pin)
    if humidity is not None and temperature is not None:
        data={"temperature":temperature, "humidity":humidity, "timestamp":str(datetime.now())}
        payload=json.dumps(data)
        publish.single(TOPIC, payload, hostname=BROKER)
        print("PUBLISHED: ", payload)
    else:
        print("Sensor reader failed")
    time.sleep(10)