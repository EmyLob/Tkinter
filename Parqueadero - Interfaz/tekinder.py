import tkinter as ventana
from tkinter import messagebox
from Parqueadero import Parqueadero
from Usuario import Usuario
from Carro import Carro

Car=None
user=None
parking=None

obj_visual = ventana.Tk()

obj_visual.title("Parqueadero")
obj_visual.geometry("600x800")
obj_visual.config(bg="#f5f7fa")

seccion=ventana.Frame(obj_visual, bg="#f5f7fa", padx=30, pady=30)
seccion.pack()

titulo=ventana.Label(seccion, text="PARQUEADERO", font=("Arial", 20, "italic"),bg="#f5f7fa")
titulo.grid(row=0, column=0, columnspan=2, pady=20)

# Informacion del usuario
Label4=ventana.Label(seccion, text="Infromacion del usuario",font=("Arial", 12, "roman"), bg="#f5f7fa")
Label4.grid(row=1, column=0, columnspan=2, pady=15)

label1=ventana.Label(seccion, text="Nombre del usuario:", bg="#f5f7fa")
label1.grid(row=2 , column=0, sticky="w", pady=5)

Entry_user= ventana.Entry(seccion)
Entry_user.grid(row=2, column=1, pady=5, padx=10)

label2=ventana.Label(seccion, text="Cedula del usuario:", bg="#f5f7fa")
label2.grid(row=3, column=0, sticky="w", pady=5)

Entry_cedula= ventana.Entry(seccion)
Entry_cedula.grid(row=3, column=1, pady=5, padx=10)

Label3=ventana.Label(seccion, text="Tipo de Usuario:", bg="#f5f7fa")
Label3.grid(row=4, column=0, sticky="w", pady=5)

opcion = ventana.StringVar()
rb1 = ventana.Radiobutton(seccion, text="Administrador",bg="#f5f7fa", variable=opcion, value="Administrador")
rb1.grid(row=4, column=1, sticky="w")

rb2 = ventana.Radiobutton(seccion, text="Cliente", bg="#f5f7fa", variable=opcion, value="Cliente")
rb2.grid(row=5, column=1, sticky="w")

# Informacion del auto
Label4=ventana.Label(seccion, text="Infromacion del auto",font=("Arial", 12, "roman"), bg="#f5f7fa")
Label4.grid(row=6, column=0, columnspan=2, pady=15)

Label5=ventana.Label(seccion, text="Placa del Auto:", bg="#f5f7fa")
Label5.grid(row=7, column=0, sticky="w", pady=5)

Entry_placa=ventana.Entry(seccion)
Entry_placa.grid(row=7, column=1, pady=5, padx=10)

Label6=ventana.Label(seccion, text="Tipo de Auto:",bg="#f5f7fa")
Label6.grid(row=8, column=0, sticky="w", pady=5)

Entry_type=ventana.Entry(seccion)
Entry_type.grid(row=8, column=1, pady=5, padx=10)

label7=ventana.Label(seccion, text="Color del Auto", bg="#f5f7fa" )
label7.grid(row=9, column=0, sticky="w", pady=5)

Entry_color=ventana.Entry(seccion)
Entry_color.grid(row=9, column=1, pady=5, padx=10)

# Informacion del parqueadero
Label4=ventana.Label(seccion, text="  Infromacion del parqueadero  ",font=("Arial", 12, "roman"), bg="#f5f7fa")
Label4.grid(row=10, column=0, columnspan=2, pady=15)

label8=ventana.Label(seccion, text="Puesto", bg="#f5f7fa" )
label8.grid(row=11, column=0, sticky="w", pady=5)

Entry_puesto=ventana.Entry(seccion)
Entry_puesto.grid(row=11, column=1, pady=5, padx=10)

label9=ventana.Label(seccion, text="Fecha", bg="#f5f7fa" )
label9.grid(row=12, column=0, sticky="w", pady=5)

Entry_fecha=ventana.Entry(seccion)
Entry_fecha.grid(row=12, column=1, pady=5, padx=10)

label10=ventana.Label(seccion, text="Hora de entrada", bg="#f5f7fa" )
label10.grid(row=13, column=0, sticky="w", pady=5)

Entry_entrada=ventana.Entry(seccion)
Entry_entrada.grid(row=13, column=1, pady=5, padx=10)

label11=ventana.Label(seccion, text="Hora de salida", bg="#f5f7fa" )
label11.grid(row=14, column=0, sticky="w", pady=5)

Entry_salida=ventana.Entry(seccion)
Entry_salida.grid(row=14, column=1, pady=5, padx=10)

label12=ventana.Label(seccion, text="Estado", bg="#f5f7fa" )
label12.grid(row=15, column=0, sticky="w", pady=5)

Entry_estado=ventana.Entry(seccion)
Entry_estado.grid(row=15, column=1, pady=5, padx=10)

# Boton Guardar
boton_guardar= ventana.Button(seccion, text="Guardar Datos",font=("Arial",8, "roman") , width=12,bg="#FF6600", fg="white", command=lambda: guardar_info(Entry_user,Entry_cedula,opcion,Entry_placa,Entry_type,Entry_color,Entry_puesto,Entry_fecha,Entry_entrada,Entry_salida,Entry_estado))
boton_guardar.grid(row=16, column=0, pady=20)

def guardar_info(Entry_user,Entry_cedula,opcion,Entry_placa,Entry_type,Entry_color,Entry_puesto,Entry_fecha,Entry_entrada,Entry_salida,Entry_estado):
    global user, Car, parking

    nombre=Entry_user.get()
    cedula=Entry_cedula.get()
    tipo_usuario = opcion.get()

    plate=Entry_placa.get()
    Type=Entry_type.get()
    color=Entry_color.get()

    entrada=Entry_entrada.get()
    salida= Entry_salida.get()
    puesto=Entry_puesto.get()
    fecha=Entry_fecha.get()
    estado=Entry_estado.get()

    user=Usuario(nombre, cedula, tipo_usuario)
    Car=Carro(plate,Type,color)

    if parking is None:
        parking = Parqueadero(user, Car, entrada, salida, puesto, fecha, estado)
    else:
        parking.user = user
        parking.car = Car
        parking.h_entrada = entrada
        parking.h_salida = salida
        parking.puesto = puesto
        parking.fecha = fecha
        parking.estado = estado

    parking.guardar_info(Car, user)

def Mostrar():
    global parking

    if parking is None:
        messagebox.showinfo("Error", "No hay datos guardados")
        return

    historial = parking.mostrar_tabla()

    if historial == "":
        messagebox.showinfo("Historial", "Historial vacío")
    else:
        messagebox.showinfo("Historial", historial)

boton_mostar=ventana.Button(seccion, text="Mostrar", font=("Arial",8, "bold"), width=12,bg="#FF9800", fg="white", command=Mostrar)
boton_mostar.grid(row=16, column=1, pady=20)

obj_visual.mainloop()