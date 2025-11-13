import tkinter as tk
import random

def change_color():
    colors = ["red", "green", "blue", "yellow", "purple", "orange", "pink", "cyan"]
    new_color = random.choice(colors)
    color_panel.config(bg=new_color)
    color_label.config(text=f"Текущий цвет: {new_color}")

def reset_color():
    color_panel.config(bg="white")
    color_label.config(text="Текущий цвет: white")

root = tk.Tk()
root.title("Смена цвета")
root.geometry("400x350")

title_label = tk.Label(root, text="Цветная панель", 
                      font=("Arial", 16, "bold"), pady=10)
title_label.pack()

color_panel = tk.Frame(root, bg="white", width=300, height=150)
color_panel.pack(pady=20)
color_panel.pack_propagate(False)

color_label = tk.Label(root, text="Текущий цвет: white", 
                      font=("Arial", 12))
color_label.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

color_button = tk.Button(button_frame, text="Сменить цвет", 
                        command=change_color, 
                        font=("Arial", 12), bg="lightgreen", width=12)
color_button.pack(side=tk.LEFT, padx=10)

reset_button = tk.Button(button_frame, text="Сбросить", 
                        command=reset_color, 
                        font=("Arial", 12), bg="lightcoral", width=8)
reset_button.pack(side=tk.LEFT, padx=10)

root.mainloop()
