# Program Name: Assignment3.py
# Course: IT3883/Section W01
# Student Name: Zachary Beasley
# Assignment Number: Assignment 3
# Due Date: 03/08/2026
# Purpose: This program creates a GUI that converts Miles per Gallon (MPG)
# into Kilometers per Liter (km/l). The conversion updates automatically
# whenever the user types a value. The program also handles invalid input
# (letters or blank values) without crashing.
# Resources Used: Class lecture notes, Python documentation, personal practice with Tkinter.

import tkinter as tk

MPG_TO_KML = 0.425143707


def convert(*args):
    try:
        mpg = float(mpg_var.get())
        result = mpg * MPG_TO_KML
        kml_var.set(round(result, 4))
    except:
        kml_var.set("")


window = tk.Tk()
window.title("MPG to KM/L Converter")
window.geometry("300x150")

mpg_var = tk.StringVar()
kml_var = tk.StringVar()

mpg_var.trace("w", convert)

mpg_label = tk.Label(window, text="Miles per Gallon (MPG):")
mpg_label.pack(pady=5)

mpg_entry = tk.Entry(window, textvariable=mpg_var)
mpg_entry.pack()

kml_label = tk.Label(window, text="Kilometers per Liter (KM/L):")
kml_label.pack(pady=5)

kml_result = tk.Label(window, textvariable=kml_var)
kml_result.pack()

window.mainloop()