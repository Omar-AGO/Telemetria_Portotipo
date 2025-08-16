import serial
from datetime import datetime, timedelta
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

root = tk.Tk()
root.title("Control y Automatizacion")
root.geometry("800x600") 

root.configure(bg="#132043")
text_color = "white"

subtitle_label = tk.Label(root, text="3er Departamental", font=("Arial", 16, "bold"), fg=text_color, bg="#132043")
subtitle_label.pack(pady=10)

serialPort = 'COM7'
baudRate = 9600

try:
    serialConnection = serial.Serial(serialPort, baudRate)
except Exception as e:
    print(f'NO SE PUEDE CONECTAR AL PUERTO: {e}')
    exit()

numData = 1
sensor_names = ["corriente"]

labels = []
for i in range(numData):
    label = tk.Label(root, text=f'{sensor_names[i]}: 0.00', font=("Arial", 14), fg=text_color, bg="#132043")
    label.pack(pady=10)
    labels.append(label)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6, 6))
fig.tight_layout(pad=3.0)

x_data = []
velocidad_data = []
estado_carga_data = []

def update_plot(frame):
    ax1.cla()
    ax2.cla()

    ax1.set_title("Velocidad")
    ax2.set_title("Estado de carga (%)")

    ax1.plot(x_data, velocidad_data, label="Velocidad", color="blue")
    ax2.plot(x_data, estado_carga_data, label="Estado de carga (%)", color="green")

    ax1.legend(loc="upper right")
    ax2.legend(loc="upper right")

def getSerialData():
    try:
        line = serialConnection.readline().strip()
        values = line.split(b',')
        if len(values) == numData:
            current_time = datetime.now()
            x_data.append(current_time.strftime('%H:%M:%S'))
            if len(x_data) > 20:
                x_data.pop(0)
                velocidad_data.pop(0)
                estado_carga_data.pop(0)
            for i in range(numData):
                try:
                    value = float(values[i])
                    if sensor_names[i] == "Velocidad":
                        velocidad_data.append(value)
                    elif sensor_names[i] == "Estado de carga (%)":
                        estado_carga_data.append(value)
                    labels[i].config(text=f'{sensor_names[i]}: {value:.2f}')
                except ValueError as e:
                    print(f'Error al convertir valor en posición {i}: {e}')
    except Exception as e:
        print(f'Error al leer del puerto serial: {e}')
    
    root.after(100, getSerialData)

def on_closing():
    try:
        serialConnection.close()
    except Exception as e:
        print(f'Error al cerrar el puerto serial: {e}')
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

ani = FuncAnimation(fig, update_plot, interval=1000)
root.after(10, getSerialData) 

root.mainloop()
