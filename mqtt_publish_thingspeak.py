import paho.mqtt.client as mqtt
import Adafruit_DHT
import time

sensor=Adafruit_DHT.DHT11
pin=17

#ThingSpeak
channel_id="3299468"
client=mqtt.Client(client_id="rpi_client")
client.username_pw_set(username="mwa0000040780786", password="63YT67J3VQKZR0FG")
client.connect("mqtt3.thingspeak.com", 1883, 60)
topic=f"channels/{channel_id}/publish"


while True:
    humidity, temperature=Adafruit_DHT.read_retry(sensor, pin)
    if humidity is not None and temperature is not None:
        payload=f"field1={temperature}&field2={humidity}"
        client.publish(topic, payload)
        print("Sent to ThingSpeak: ", payload)
    else:
        print("Sensor reader failed")
    time.sleep(900)