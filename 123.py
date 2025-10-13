import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Калькулятор оценок")
window.geometry("500x400")

spisok_osenok = []

def dobavit_otsenku():
    text_otsenki = pole_vvoda.get().strip()
    if text_otsenki == "":
        messagebox.showwarning("Ошибка", "Введите оценку!")
        return

    try:
        otsenka = float(text_otsenki)
        if otsenka < 1 or otsenka > 5:
            messagebox.showwarning("Ошибка", "Оценка должна быть от 1 до 5!")
            return
        spisok_osenok.append(otsenka)
        spisok.insert(tk.END, str(otsenka))
        pole_vvoda.delete(0, tk.END)
        poschitat_srednee()
    except ValueError:
        messagebox.showerror("Ошибка", "Это не число!")

def poschitat_srednee():
    if len(spisok_osenok) == 0:
        label_srednee.config(text="Средний балл: —")
    else:
        srednee = sum(spisok_osenok) / len(spisok_osenok)
        label_srednee.config(text=f"Средний балл: {srednee:.2f}")

def ochistit_vse():
    spisok_osenok.clear()
    spisok.delete(0, tk.END)
    pole_vvoda.delete(0, tk.END)
    pole_poyasneniya.delete("1.0", tk.END)  # ← теперь правильно!
    label_srednee.config(text="Средний балл: —")

# Виджеты
tk.Label(window, text="Введите оценку (от 1 до 5):").pack(pady=5)
pole_vvoda = tk.Entry(window, width=10)
pole_vvoda.pack()

tk.Button(window, text="Добавить оценку", command=dobavit_otsenku).pack(pady=5)

ramka_spiska = tk.Frame(window)
ramka_spiska.pack(pady=10, fill=tk.BOTH, expand=True)

polosa = tk.Scrollbar(ramka_spiska)
polosa.pack(side=tk.RIGHT, fill=tk.Y)

spisok = tk.Listbox(ramka_spiska, yscrollcommand=polosa.set)
spisok.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
polosa.config(command=spisok.yview)

tk.Label(window, text="Пояснение (можно не писать):").pack(pady=(10, 0))
pole_poyasneniya = tk.Text(window, height=4, width=50)  # ← и здесь!
pole_poyasneniya.pack(pady=5)

label_srednee = tk.Label(window, text="Средний балл: —", font=("Arial", 12))
label_srednee.pack(pady=10)

tk.Button(window, text="Очистить всё", command=ochistit_vse).pack()

window.mainloop()