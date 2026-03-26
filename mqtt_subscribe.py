import paho.mqtt.client as mqtt

BROKER="test.mosquitto.org"
PORT=1883
TOPIC="23mcce02/dht/data"

#Connection success
def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker")
    client.subscribe(TOPIC)

#Message received
def on_message(client, userdata, msg):
    data=msg.payload.decode()
    print("Received data: ", msg.payload.decode())
    
#client creation
client=mqtt.Client()

client.on_connect=on_connect
client.on_message=on_message

#connect to broker
client.connect(BROKER, PORT, 60)
print("Waiting for sensor data...")
#Listen loop
client.loop_forever()