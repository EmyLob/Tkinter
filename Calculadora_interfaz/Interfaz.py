import tkinter as ventana
from tkinter import messagebox
from usurario import Usuario
from calculadora import Calculadora

user = None
calcu = Calculadora("25/02/2026")

obj_v = ventana.Tk()
obj_v.title("Calculadora")
obj_v.geometry("400x600")
obj_v.config(bg="#f5f7fa")
obj_v.resizable(False, False)

def operar(boton, obj_1, obj_2):
    global user

    try:
        if user is None:
            nombre = Entry_nombre.get()
            cedula = Entry_cedula.get()

            if nombre == "" or cedula == "":
                resultado_label.config(text="Debe ingresar nombre y cédula")
                return

            user = Usuario(nombre, cedula)

        operacion = boton.cget("text")
        num1 = float(obj_1.get())
        num2 = float(obj_2.get())

        calcu.operar(operacion, num1, num2)
        calcu.guardar_info(user)

        resultado_label.config(text=calcu.mostar_info())

    except ValueError:
        resultado_label.config(text="Ingrese números válidos")

def limpiar():
    global user
    
    Entry_nombre.delete(0, ventana.END)
    Entry_cedula.delete(0, ventana.END)
    Entry_num1.delete(0, ventana.END)
    Entry_num2.delete(0, ventana.END)

    resultado_label.config(text="")
    
    user = None

def mostrar_historial():
    global calcu
    
    historial = calcu.mostar_info()
    
    if historial == "":
        messagebox.showinfo("Historial", "No hay operaciones registradas.")
    else:
        messagebox.showinfo("Historial de operaciones", historial)

seccion = ventana.Frame(obj_v, bg="#f5f7fa", padx=30, pady=30)
seccion.pack()

titulo = ventana.Label(seccion, text="CALCULADORA",font=("Arial", 20, "bold"),bg="#f5f7fa")
titulo.grid(row=0, column=0, columnspan=2, pady=10)

ventana.Label(seccion, text="Nombre del usuario",bg="#f5f7fa").grid(row=1, column=0, sticky="w")

Entry_nombre = ventana.Entry(seccion, width=25)
Entry_nombre.grid(row=2, column=0, columnspan=2, pady=5)

ventana.Label(seccion, text="Cedula del usuario",bg="#f5f7fa").grid(row=3, column=0, sticky="w")

Entry_cedula = ventana.Entry(seccion, width=25)
Entry_cedula.grid(row=4, column=0, columnspan=2, pady=5)

ventana.Label(seccion, text="Numero 1",bg="#f5f7fa").grid(row=5, column=0, sticky="w")

Entry_num1 = ventana.Entry(seccion, width=25)
Entry_num1.grid(row=6, column=0, columnspan=2, pady=5)

ventana.Label(seccion, text="Numero 2",bg="#f5f7fa").grid(row=7, column=0, sticky="w")

Entry_num2 = ventana.Entry(seccion, width=25)
Entry_num2.grid(row=8, column=0, columnspan=2, pady=5)

boton_suma = ventana.Button(seccion, text="Sumar", width=12,bg="#4CAF50", fg="white",command=lambda: operar(boton_suma, Entry_num1, Entry_num2))
boton_suma.grid(row=9, column=0, pady=5)

boton_resta = ventana.Button(seccion, text="Restar", width=12,bg="#2196F3", fg="white", command=lambda: operar(boton_resta, Entry_num1, Entry_num2))
boton_resta.grid(row=9, column=1)

boton_dividir = ventana.Button(seccion, text="Dividir", width=12,bg="#FF9800", fg="white",command=lambda: operar(boton_dividir, Entry_num1, Entry_num2))
boton_dividir.grid(row=10, column=0, pady=5)

boton_multi = ventana.Button(seccion, text="Multiplicar", width=12,bg="#9C27B0", fg="white",command=lambda: operar(boton_multi, Entry_num1, Entry_num2))
boton_multi.grid(row=10, column=1)

boton_limpiar = ventana.Button(seccion, text="Limpiar", width=25,bg="#f44336", fg="white",command=limpiar)
boton_limpiar.grid(row=11, column=0, columnspan=2, pady=10)

boton_historial = ventana.Button(seccion, text="Historial",width=25, bg="#607D8B", fg="white",command=mostrar_historial)
boton_historial.grid(row=12, column=0, columnspan=2, pady=5)

resultado_label = ventana.Label(obj_v, text="",bg="#f5f7fa",font=("Arial", 10))
resultado_label.pack(pady=10)

obj_v.mainloop()