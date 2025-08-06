import tkinter as tk
from tkinter import ttk


def convert():
    fahrenheit = float(fahrenheit_entry.get())
    celsius = "%.2f" % ((fahrenheit - 32) * 5 / 9)
    print(celsius)
    celsius_label.config(text=f"Temperature in Celsius: {celsius}")
    # celsius_entry.setvar(celsius)
    celsius_label2.config(text=celsius)


root = tk.Tk()
root.title("Fahrenheit to Celsius Converter")

frame = ttk.Frame(root, padding="10")
frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.S, tk.N))

fahrenheit_label = ttk.Label(frame, text="Enter temperature in Fahrenheit: ")
fahrenheit_label.grid(row=0, column=0, sticky=tk.W)

fahrenheit_entry = ttk.Entry(frame, width=15)
fahrenheit_entry.grid(row=0, column=1, sticky=tk.W)
fahrenheit_entry.focus()

convert_button = ttk.Button(frame, text="Convert", command=convert)
convert_button.grid(row=1, column=1, sticky=tk.E)

celsius_label = ttk.Label(frame, text="Temperature in Celsius: ")
celsius_label.grid(row=2, sticky=tk.W)

celsius_label2 = ttk.Label(frame)
celsius_label2.grid(row=2, column=1, sticky=tk.W)

root.mainloop()
