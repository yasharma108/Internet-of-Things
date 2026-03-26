import Adafruit_DHT
import mysql.connector
import time
from datetime import datetime
from cryptography.fernet import Fernet
import json

sensor=Adafruit_DHT.DHT11
pin=17#DHT11 on pin 17

# connecting to database
db=mysql.connector.connect(host="localhost", user="root", password="", database="23mcce02")
cursor=db.cursor()
#encryption
with open("secret.key", "rb") as key_file:
    key=key_file.read()
fernet=Fernet(key)

while True:
    humidity, temperature=Adafruit_DHT.read_retry(sensor, pin)
    if humidity is not None and temperature is not None:
        timestamp=datetime.now()
        data={"temperature": temperature, "humidity": humidity, "timestamp": str(timestamp)}
        json_data=json.dumps(data)
        encrypted_data=fernet.encrypt(json_data.encode())
        sql="""insert into sensor_logs (temperature, humidity, timestamp, encrypted_data) values (%s, %s, %s, %s)"""
        values=(temperature, humidity, timestamp, encrypted_data.decode())
        cursor.execute(sql, values)
        db.commit()
        
        print("Data inserted: ", temperature, humidity, timestamp)#it will output what data inserted in database
        
    else:
         print("Sensor reading failed")#it will print that sensor reading failed
    time.sleep(900)#15 minutes