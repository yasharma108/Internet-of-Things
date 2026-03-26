import tkinter as tk
from tkinter import ttk
import mysql.connector
from cryptography.fernet import Fernet
import json
with open("secret.key", "rb") as key_file:
    key=key_file.read()
fernet=Fernet(key)
db=mysql.connector.connect(host="localhost", user="root", password="", database="23mcce02")
cursor=db.cursor()
root=tk.Tk()
root.title("IoT Sensor Dashboard | DHT11 Sensor Logs")
root.geometry("500x400")
title=tk.Label(root, text="DHT11 Sensor Monitor", font=("Arial", 18))
title.pack(pady=10)

#table
tree=ttk.Treeview(root, columns=("Temperature", "Humidity", "Time"), show="headings")

tree.heading("Temperature", text="Temperature(°C)")
tree.heading("Humidity", text="Humidity(%)")
tree.heading("Time", text="Timestamp")
tree.pack(fill="both", expand=True)

def load_data():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("select encrypted_data from sensor_logs order by id desc limit 10")
    rows=cursor.fetchall()
    for r in rows:
        encrypted =r[0]
        if isinstance(encrypted, bytes):
            encrypted=encrypted.decode()
        decrypted = fernet.decrypt(encrypted.encode()).decode()
        data=json.loads(decrypted)
        tree.insert("", "end", values=(data["temperature"], data["humidity"], data["timestamp"]))
    root.after(15000, load_data)
refresh_btn=tk.Button(root, text="Refresh Data", command=load_data)
refresh_btn.pack(pady=10)
load_data()
root.mainloop()
        