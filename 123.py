from tkinter import*
window = Tk()
label = Label(window, text="", width=12, font=("Arial", 12), bg="white")
label.pack(pady=5)
label2 = Label(window, text="", width=12, font=("Arial", 12), bg="white")
label2.pack(pady=10)

def red_click():
    label.config(text="красный")
    label2.config(text="#ff0000")

def orange_click():
    label2.config(text="#ff7d00")
    label.config(text="оранжевый")

def yellow_click():
    label2.config(text="#ffff00")
    label.config(text="желтый")

def green_click():
    label2.config(text="#00ff00")
    label.config(text="зеленый")

def lightblue_click():
    label2.config(text="#007dff")
    label.config(text="голубой")

def blue_click():
    label2.config(text="#0000ff")
    label.config(text="синий")

def violet_click():
    label2.config(text="#7d00ff")
    label.config(text="фиолетовый")
btn  = Button(window, bg="#ff0000", width=12, command=red_click)
btn1 = Button(window, bg="#ff7d00", width=12, command=orange_click)
btn2 = Button(window, bg="#00ff00", width=12, command=green_click)
btn3 = Button(window, bg="#007dff", width=12, command=lightblue_click)
btn4 = Button(window, bg="#0000ff", width=12, command=blue_click)
btn5 = Button(window, bg="#7d00ff", width=12, command=violet_click)
btn6 = Button(window, bg="#ffff00", width=12, command=yellow_click)
btn.pack(padx = 150, pady = 0)
btn1.pack(padx = 150, pady = 0)
btn6.pack(padx = 150, pady = 0)
btn2.pack(padx = 150, pady = 0)
btn3.pack(padx = 150, pady = 0)
btn4.pack(padx = 150, pady = 0)
btn5.pack(padx = 150, pady = 0)
window.mainloop()