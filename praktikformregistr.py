import tkinter as tk
from tkinter import messagebox

def register():
    username = entry_username.get()
    password = entry_password.get()
    confirm_password = entry_confirm_password.get()
    if not username or not password or not confirm_password:
        label_error.config(text="Все поля должны быть заполнены!", fg="red")
        return
    if password != confirm_password:
        label_error.config(text="Пароли не совпадают!", fg="red")
        return
    label_error.config(text="Регистрация успешна!", fg="green")
    messagebox.showinfo("Успех", f"Пользователь {username} успешно зарегистрирован!")
    entry_username.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    entry_confirm_password.delete(0, tk.END)
root = tk.Tk()
root.title("Форма регистрации")
root.geometry("350x250")
root.resizable(False, False)
frame = tk.Frame(root, padx=20, pady=20)
frame.pack(expand=True)

tk.Label(frame, text="Имя пользователя:").grid(row=0, column=0, sticky="w", pady=5)
entry_username = tk.Entry(frame, width=30)
entry_username.grid(row=0, column=1, pady=5, padx=10)

tk.Label(frame, text="Пароль:").grid(row=1, column=0, sticky="w", pady=5)
entry_password = tk.Entry(frame, show="*", width=30)
entry_password.grid(row=1, column=1, pady=5, padx=10)

tk.Label(frame, text="Подтверждение пароля:").grid(row=2, column=0, sticky="w", pady=5)
entry_confirm_password = tk.Entry(frame, show="*", width=30)
entry_confirm_password.grid(row=2, column=1, pady=5, padx=10)

btn_register = tk.Button(frame, text="Зарегистрироваться", command=register, width=20)
btn_register.grid(row=3, column=0, columnspan=2, pady=15)

label_error = tk.Label(frame, text="", font=("Arial", 10))
label_error.grid(row=4, column=0, columnspan=2)

root.mainloop()