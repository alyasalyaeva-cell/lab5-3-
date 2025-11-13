import tkinter as tk
from tkinter import ttk

def show_tab_content():
    current_tab = notebook.index(notebook.select())
    content_label.config(text=f"Активная вкладка: {current_tab + 1}")

root = tk.Tk()
root.title("Приложение с вкладками")
root.geometry("500x400")

notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True, padx=10, pady=10)

tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Вкладка 1")

label1 = tk.Label(tab1, text="Содержимое первой вкладки", 
                 font=("Arial", 12), pady=20)
label1.pack()

button1 = tk.Button(tab1, text="Кнопка 1", font=("Arial", 10))
button1.pack(pady=5)

tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Вкладка 2")

label2 = tk.Label(tab2, text="Содержимое второй вкладки", 
                 font=("Arial", 12), pady=20)
label2.pack()

entry2 = tk.Entry(tab2, width=20, font=("Arial", 10))
entry2.pack(pady=5)

tab3 = ttk.Frame(notebook)
notebook.add(tab3, text="Вкладка 3")

label3 = tk.Label(tab3, text="Содержимое третьей вкладки", 
                 font=("Arial", 12), pady=20)
label3.pack()

check_var = tk.BooleanVar()
check_button = tk.Checkbutton(tab3, text="Опция", variable=check_var)
check_button.pack(pady=5)

info_frame = tk.Frame(root)
info_frame.pack(pady=10)

content_label = tk.Label(info_frame, text="Активная вкладка: 1", 
                        font=("Arial", 10))
content_label.pack()

show_button = tk.Button(info_frame, text="Показать активную вкладку", 
                       command=show_tab_content)
show_button.pack(pady=5)

root.mainloop()
