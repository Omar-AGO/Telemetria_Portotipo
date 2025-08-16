import tkinter as tk
from tkinter import Scale, Button
import serial
from PIL import Image, ImageTk

ser = serial.Serial('COM6', 9600)

def set_speed():
    speed = speed_slider.get()
    ser.write(str(speed).encode()) 

def increase_speed():
    ser.write(b'U') 

def decrease_speed():
    ser.write(b'D')

root = tk.Tk()
root.title("Control de Velocidad PWM y Visualización de Temperatura")

up_image = Image.open("C:/Users/omrol/OneDrive/Escritorio/up_arrow.jpg")  
down_image = Image.open("C:/Users/omrol/OneDrive/Escritorio/down_arrow.jpg")  

up_image = up_image.resize((30, 30), Image.ANTIALIAS)
down_image = down_image.resize((30, 30), Image.ANTIALIAS)

up_icon = ImageTk.PhotoImage(up_image)
down_icon = ImageTk.PhotoImage(down_image)

increase_button = Button(root, text="Subir Velocidad", command=increase_speed, image=up_icon, compound=tk.LEFT)
increase_button.pack(pady=5)

decrease_button = Button(root, text="Bajar Velocidad", command=decrease_speed, image=down_icon, compound=tk.LEFT)
decrease_button.pack(pady=5)

root.mainloop()