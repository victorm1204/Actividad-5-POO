
import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime

# Clase Huesped
class Huesped:
    def __init__(self,nombres,apellidos,documento):
        self.nombres=nombres
        self.apellidos=apellidos
        self.documento_identidad=documento
        self.fecha_ingreso=None
        self.fecha_salida=None

    def set_fecha_ingreso(self,fecha):
        self.fecha_ingreso=fecha

    def set_fecha_salida(self,fecha):
        self.fecha_salida=fecha

    def get_fecha_ingreso(self):
        return self.fecha_ingreso

    def obtener_dias_alojamiento(self):
        return (self.fecha_salida-self.fecha_ingreso).days

# Clase Habitacion
class Habitacion:
    def __init__(self,numero,disponible,precio):
        self.numero_habitacion=numero
        self.disponible=disponible
        self.precio_dia=precio
        self.huesped=None

    def get_numero_habitacion(self):
        return self.numero_habitacion

    def get_disponible(self):
        return self.disponible

    def get_precio_dia(self):
        return self.precio_dia

    def get_huesped(self):
        return self.huesped

    def set_huesped(self,huesped):
        self.huesped=huesped

    def set_disponible(self,disponible):
        self.disponible=disponible

# Clase Hotel
class Hotel:
    def __init__(self):
        self.lista_habitaciones=[]
        for numero in range(1,11):
            precio=120000 if numero<=5 else 160000
            self.lista_habitaciones.append(Habitacion(numero,True,precio))

    def buscar_fecha_ingreso_habitacion(self,numero):
        for habitacion in self.lista_habitaciones:
            if habitacion.numero_habitacion==numero and habitacion.huesped:
                return habitacion.huesped.get_fecha_ingreso()
        return None

    def buscar_habitacion_ocupada(self,numero):
        for habitacion in self.lista_habitaciones:
            if habitacion.numero_habitacion==numero:
                return not habitacion.disponible
        return False

# Clase VentanaIngreso
class VentanaIngreso:
    def __init__(self,hotel,numero):
        self.hotel=hotel
        self.numero=numero
        self.ventana=tk.Toplevel()
        self.ventana.title("Ingreso de huesped")
        self.ventana.geometry("420x350")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        tk.Label(self.ventana,text=f"Habitacion: {self.numero}",font=("Arial",14),bg="#ADD8E6").pack(pady=10)

        marco=tk.Frame(self.ventana,bg="#ADD8E6")
        marco.pack(pady=5)

        tk.Label(marco,text="Fecha de ingreso (AAAA-MM-DD):",bg="#ADD8E6",font=("Arial",10)).grid(row=0,column=0,padx=5,pady=7,sticky="w")
        self.fecha=tk.Entry(marco,font=("Arial",10),width=22)
        self.fecha.grid(row=0,column=1,pady=7)

        tk.Label(marco,text="Nombre:",bg="#ADD8E6",font=("Arial",10)).grid(row=1,column=0,padx=5,pady=7,sticky="w")
        self.nombre=tk.Entry(marco,font=("Arial",10),width=22)
        self.nombre.grid(row=1,column=1,pady=7)

        tk.Label(marco,text="Apellidos:",bg="#ADD8E6",font=("Arial",10)).grid(row=2,column=0,padx=5,pady=7,sticky="w")
        self.apellidos=tk.Entry(marco,font=("Arial",10),width=22)
        self.apellidos.grid(row=2,column=1,pady=7)

        tk.Label(marco,text="Documento de identidad:",bg="#ADD8E6",font=("Arial",10)).grid(row=3,column=0,padx=5,pady=7,sticky="w")
        self.documento=tk.Entry(marco,font=("Arial",10),width=22)
        self.documento.grid(row=3,column=1,pady=7)

        tk.Button(self.ventana,text="Aceptar",bg="green",fg="white",font=("Arial",10),command=self.registrar_ingreso).pack(side="left",padx=110,pady=15)
        tk.Button(self.ventana,text="Cancelar",bg="green",fg="white",font=("Arial",10),command=self.ventana.destroy).pack(side="left",pady=15)

    def registrar_ingreso(self):
        nombre=self.nombre.get().strip()
        apellidos=self.apellidos.get().strip()
        documento=self.documento.get().strip()
        fecha=self.fecha.get().strip()

        if not nombre or not apellidos or not documento or not fecha:
            messagebox.showerror("Error","Todos los campos son obligatorios")
            return

        if not documento.isdigit():
            messagebox.showerror("Error","El documento debe contener solamente números")
            return

        try:
            fecha_ingreso=datetime.strptime(fecha,"%Y-%m-%d").date()
            if fecha_ingreso>datetime.today().date():
                messagebox.showerror("Error","La fecha de ingreso no puede ser futura")
                return
        except ValueError:
            messagebox.showerror("Error","La fecha no está en el formato solicitado")
            return

        habitacion=self.hotel.lista_habitaciones[self.numero-1]

        if not habitacion.disponible:
            messagebox.showerror("Error","La habitación está ocupada")
            return

        huesped=Huesped(nombre,apellidos,documento)
        huesped.set_fecha_ingreso(fecha_ingreso)
        habitacion.set_huesped(huesped)
        habitacion.set_disponible(False)

        messagebox.showinfo("Mensaje","El huésped ha sido registrado")
        self.ventana.destroy()

# Clase VentanaHabitaciones
class VentanaHabitaciones:
    def __init__(self,hotel):
        self.hotel=hotel
        self.ventana=tk.Toplevel()
        self.ventana.title("Habitaciones")
        self.ventana.geometry("650x340")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        tk.Label(self.ventana,text="Disponibilidad de habitaciones",font=("Arial",15),bg="#ADD8E6").pack(pady=12)

        marco=tk.Frame(self.ventana,bg="#ADD8E6")
        marco.pack(pady=5)

        for i,habitacion in enumerate(self.hotel.lista_habitaciones):
            fila=i//5
            columna=i%5
            estado="Disponible" if habitacion.disponible else "No disponible"
            tk.Label(marco,text=f"Habitación {habitacion.numero_habitacion}\n{estado}\n${habitacion.precio_dia:,}/día",font=("Arial",9),bg="#ADD8E6",width=17,height=4,relief="groove").grid(row=fila,column=columna,padx=3,pady=5)

        marco_seleccion=tk.Frame(self.ventana,bg="#ADD8E6")
        marco_seleccion.pack(pady=12)

        tk.Label(marco_seleccion,text="Habitación a reservar:",font=("Arial",10),bg="#ADD8E6").pack(side="left",padx=8)

        self.numero=tk.Spinbox(marco_seleccion,from_=1,to=10,width=5,font=("Arial",10))
        self.numero.pack(side="left",padx=8)

        tk.Button(marco_seleccion,text="Aceptar",bg="green",fg="white",font=("Arial",10),command=self.seleccionar_habitacion).pack(side="left",padx=8)

    def seleccionar_habitacion(self):
        numero=int(self.numero.get())

        if self.hotel.buscar_habitacion_ocupada(numero):
            messagebox.showerror("Error","La habitación está ocupada")
            return

        VentanaIngreso(self.hotel,numero)
        self.ventana.destroy()

# Clase VentanaSalida
class VentanaSalida:
    def __init__(self,hotel,numero):
        self.hotel=hotel
        self.numero=numero
        self.habitacion=self.hotel.lista_habitaciones[numero-1]
        self.dias=0
        self.total=0

        self.ventana=tk.Toplevel()
        self.ventana.title("Salida de huespedes")
        self.ventana.geometry("420x350")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        huesped=self.habitacion.huesped

        tk.Label(self.ventana,text=f"Habitación: {self.numero}",font=("Arial",14),bg="#ADD8E6").pack(pady=10)
        tk.Label(self.ventana,text=f"Fecha de ingreso: {huesped.fecha_ingreso}",font=("Arial",10),bg="#ADD8E6").pack(pady=5)

        marco=tk.Frame(self.ventana,bg="#ADD8E6")
        marco.pack(pady=10)

        tk.Label(marco,text="Fecha de salida (AAAA-MM-DD):",font=("Arial",10),bg="#ADD8E6").grid(row=0,column=0,padx=5,pady=8)
        self.fecha=tk.Entry(marco,font=("Arial",10),width=18)
        self.fecha.grid(row=0,column=1,pady=8)

        tk.Button(self.ventana,text="Calcular",font=("Arial",10),bg="green",fg="white",command=self.calcular_pago).pack(pady=8)

        self.resultado=tk.Label(self.ventana,text="Cantidad de días: \nTotal: $",font=("Arial",11),bg="#ADD8E6")
        self.resultado.pack(pady=8)

        self.registrar=tk.Button(self.ventana,text="Registrar salida",font=("Arial",10),bg="green",fg="white",state="disabled",command=self.registrar_salida)
        self.registrar.pack(pady=8)

    def calcular_pago(self):
        fecha_salida=self.fecha.get().strip()

        try:
            fecha=datetime.strptime(fecha_salida,"%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Error","La fecha no está en el formato solicitado")
            return

        fecha_ingreso=self.habitacion.huesped.get_fecha_ingreso()

        if fecha<=fecha_ingreso:
            messagebox.showerror("Error","La fecha de salida debe ser mayor que la fecha de ingreso")
            self.registrar.config(state="disabled")
            return

        self.habitacion.huesped.set_fecha_salida(fecha)
        self.dias=self.habitacion.huesped.obtener_dias_alojamiento()
        self.total=self.dias*self.habitacion.get_precio_dia()

        self.resultado.config(text=f"Cantidad de días: {self.dias}\nTotal: ${self.total:,.2f}")
        self.registrar.config(state="normal")

    def registrar_salida(self):
        self.habitacion.set_huesped(None)
        self.habitacion.set_disponible(True)

        messagebox.showinfo("Mensaje","Se ha registrado la salida del huésped")
        self.ventana.destroy()

# Clase VentanaPrincipal
class VentanaPrincipal:
    def __init__(self,ventana,hotel):
        self.ventana=ventana
        self.hotel=hotel
        self.ventana.title("Hotel")
        self.ventana.geometry("400x250")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        barra=tk.Menu(self.ventana)
        menu=tk.Menu(barra,tearoff=0)
        menu.add_command(label="Consultar habitaciones",command=self.consultar_habitaciones)
        menu.add_command(label="Salida de huéspedes",command=self.salida_huespedes)
        barra.add_cascade(label="Menú",menu=menu)
        self.ventana.config(menu=barra)

        tk.Label(self.ventana,text="Sistema de gestión del hotel",font=("Arial",16),bg="#ADD8E6").pack(pady=40)
        tk.Label(self.ventana,text="Seleccione una opción en el menú superior.",font=("Arial",10),bg="#ADD8E6").pack(pady=10)

    def consultar_habitaciones(self):
        VentanaHabitaciones(self.hotel)

    def salida_huespedes(self):
        numero=simpledialog.askinteger("Salida de huéspedes","Ingrese número de habitación",parent=self.ventana,minvalue=1,maxvalue=10)

        if numero is None:
            return

        if not self.hotel.buscar_habitacion_ocupada(numero):
            messagebox.showerror("Error","La habitación ingresada no ha sido ocupada")
            return

        VentanaSalida(self.hotel,numero)

# Clase Principal
def principal():
    ventana=tk.Tk()
    hotel=Hotel()
    VentanaPrincipal(ventana,hotel)
    ventana.mainloop()

principal()
