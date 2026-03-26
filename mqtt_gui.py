import tkinter as tk
import json
import paho.mqtt.client as mqtt

BROKER="test.mosquitto.org"
PORT=1883
TOPIC="23mcce02/dht/data"

#GUI
root=tk.Tk()
root.title("DHT11 Sensor monitor")
root.geometry("300x200")

temp_label=tk.Label(root, text="Temperature: --°C", font=("Arial", 14))
temp_label.pack(pady=10)

hum_label=tk.Label(root, text="Humidity: --%", font=("Arial", 14))
hum_label.pack(pady=10)

time_label=tk.Label(root, text="Timestamp: --", font=("Arial", 10))
time_label.pack(pady=10)

#MQTT functions
def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker")
    client.subscribe(TOPIC)
def on_message(client, userdata, msg):
    data=json.loads(msg.payload.decode())
    temperature=data["temperature"]
    humidity=data["humidity"]
    timestamp=data["timestamp"]
    
    #GUI labels
    temp_label.config(text=f"Temperature: {temperature} °C")
    hum_label.config(text=f"Humidity: {humidity} %C")
    time_label.config(text=f"Timestamp: {timestamp}")
    
#MQTT client
client=mqtt.Client()
client.on_connect=on_connect
client.on_message=on_message
client.connect(BROKER, PORT, 60)

client.loop_start()#Run in background
root.mainloop()