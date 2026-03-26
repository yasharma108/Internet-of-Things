from flask import Flask, request, jsonify
import mysql.connector
from cryptography.fernet import Fernet
import json
from datetime import datetime

app=Flask(__name__)

#Encryption key
with open("secret.key", "rb")as key_file:
    key=key_file.read()
fernet=Fernet(key)
    
#MySQL
db=mysql.connector.connect(host="localhost", user="root", password="", database="23mcce02")
cursor=db.cursor()

@app.route("/")
def home():
    return "IoT Sensor(DHT11) API running"

#API for receving sensor data
@app.route("/sensor", methods=["POST"])
def receive_sensor_data():
    data=request.json
    temperature=data["temperature"]
    humidity=data["humidity"]
    timestamp=datetime.now()
    
    sensor_data={"temperature":temperature, "humidity":humidity, "timestamp":str(timestamp)}
    json_data=json.dumps(sensor_data)
    encrypted=fernet.encrypt(json_data.encode())
    
    sql="""insert into sensor_logs(temperature, humidity, timestamp, encrypted_data) values(%s, %s, %s, %s)"""
    values=(temperature, humidity, timestamp, encrypted.decode())
    cursor.execute(sql, values)
    db.commit()
    return jsonify({"message": "Data stored successfully"})
#Fetch API for latest data
@app.route("/latestdata", methods=["GET"])
def get_latest():
    cursor.execute("select temperature, humidity, timestamp from sensor_logs order by id desc limit 1")
    row=cursor.fetchone()
    
    if row:
        return jsonify({"temperature":row[0], "humidity":row[1], "timestamp":str(row[2])})
    return jsonify({"message": "No data found"})
if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)