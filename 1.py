import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operation_var.get()
        
        if operation == "+":
            result = num1 + num2
        elif operation == "-":
            result = num1 - num2
        elif operation == "*":
            result = num1 * num2
        elif operation == "/":
            if num2 == 0:
                messagebox.showerror("Ошибка", "Деление на ноль!")
                return
            result = num1 / num2
        else:
            result = "Выберите операцию"
        
        result_label.config(text=f"Результат: {result}")
    except ValueError:
        messagebox.showerror("Ошибка", "Введите числа!")

root = tk.Tk()
root.title("Калькулятор")
root.geometry("400x300")

# Поля ввода
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

entry1 = tk.Entry(frame_input, width=10, font=("Arial", 14))
entry1.pack(side=tk.LEFT, padx=5)

operation_var = tk.StringVar(value="+")
operations = ["+", "-", "*", "/"]
operation_menu = tk.OptionMenu(frame_input, operation_var, *operations)
operation_menu.pack(side=tk.LEFT, padx=5)

entry2 = tk.Entry(frame_input, width=10, font=("Arial", 14))
entry2.pack(side=tk.LEFT, padx=5)

calc_button = tk.Button(root, text="Вычислить", command=calculate, 
                       font=("Arial", 12), bg="lightblue")
calc_button.pack(pady=10)

result_label = tk.Label(root, text="Результат: ", font=("Arial", 14))
result_label.pack(pady=10)

root.mainloop()
