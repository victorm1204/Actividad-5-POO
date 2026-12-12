
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from enum import Enum
import os

# Clase TipoCargo
class TipoCargo(Enum):
    DIRECTIVO="Directivo"
    ESTRATEGICO="Estratégico"
    OPERATIVO="Operativo"

# Clase TipoGenero
class TipoGenero(Enum):
    MASCULINO="Masculino"
    FEMENINO="Femenino"

# Clase Empleado
class Empleado:
    def __init__(self,nombre,apellidos,cargo,genero,salario_dia,dias_trabajados,otros_ingresos,pagos_salud,aporte_pensiones):
        self.nombre=nombre
        self.apellidos=apellidos
        self.cargo=cargo
        self.genero=genero
        self.salario_dia=salario_dia
        self.dias_trabajados=dias_trabajados
        self.otros_ingresos=otros_ingresos
        self.pagos_salud=pagos_salud
        self.aporte_pensiones=aporte_pensiones

    def calcular_nomina(self):
        return (self.salario_dia*self.dias_trabajados)+self.otros_ingresos-self.pagos_salud-self.aporte_pensiones

# Clase ListaEmpleados
class ListaEmpleados:
    def __init__(self):
        self.lista=[]

    def agregar_empleado(self,empleado):
        self.lista.append(empleado)

    def calcular_total_nomina(self):
        return sum(empleado.calcular_nomina() for empleado in self.lista)

    def obtener_matriz(self):
        datos=[]
        for empleado in self.lista:
            datos.append([empleado.nombre,empleado.apellidos,f"${empleado.calcular_nomina():,.2f}"])
        return datos

    def convertir_texto(self):
        texto=""
        for empleado in self.lista:
            texto+=f"Nombre = {empleado.nombre}\n"
            texto+=f"Apellidos = {empleado.apellidos}\n"
            texto+=f"Cargo = {empleado.cargo.value}\n"
            texto+=f"Género = {empleado.genero.value}\n"
            texto+=f"Salario por día = ${empleado.salario_dia:.2f}\n"
            texto+=f"Días trabajados = {empleado.dias_trabajados}\n"
            texto+=f"Otros ingresos = ${empleado.otros_ingresos:.2f}\n"
            texto+=f"Pagos por salud = ${empleado.pagos_salud:.2f}\n"
            texto+=f"Aporte pensiones = ${empleado.aporte_pensiones:.2f}\n"
            texto+=f"Sueldo mensual = ${empleado.calcular_nomina():.2f}\n"
            texto+="------------------------------\n"
        texto+=f"Total nómina = ${self.calcular_total_nomina():.2f}"
        return texto

# Clase VentanaAgregarEmpleado
class VentanaAgregarEmpleado:
    def __init__(self,lista):
        self.lista=lista
        self.ventana=tk.Toplevel()
        self.ventana.title("Agregar empleado")
        self.ventana.geometry("470x500")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        tk.Label(self.ventana,text="Datos del empleado",font=("Arial",16),bg="#ADD8E6").pack(pady=12)

        marco=tk.Frame(self.ventana,bg="#ADD8E6")
        marco.pack(pady=5)

        tk.Label(marco,text="Nombre:",font=("Arial",10),bg="#ADD8E6").grid(row=0,column=0,padx=8,pady=5,sticky="w")
        self.nombre=tk.Entry(marco,font=("Arial",10),width=25)
        self.nombre.grid(row=0,column=1,pady=5)

        tk.Label(marco,text="Apellidos:",font=("Arial",10),bg="#ADD8E6").grid(row=1,column=0,padx=8,pady=5,sticky="w")
        self.apellidos=tk.Entry(marco,font=("Arial",10),width=25)
        self.apellidos.grid(row=1,column=1,pady=5)

        tk.Label(marco,text="Cargo:",font=("Arial",10),bg="#ADD8E6").grid(row=2,column=0,padx=8,pady=5,sticky="w")
        self.cargo=ttk.Combobox(marco,values=["Directivo","Estratégico","Operativo"],state="readonly",width=23)
        self.cargo.current(0)
        self.cargo.grid(row=2,column=1,pady=5)

        tk.Label(marco,text="Género:",font=("Arial",10),bg="#ADD8E6").grid(row=3,column=0,padx=8,pady=5,sticky="w")
        self.genero=tk.StringVar(value="Masculino")
        tk.Radiobutton(marco,text="Masculino",variable=self.genero,value="Masculino",bg="#ADD8E6").grid(row=3,column=1,sticky="w")
        tk.Radiobutton(marco,text="Femenino",variable=self.genero,value="Femenino",bg="#ADD8E6").grid(row=3,column=1,padx=110,sticky="w")

        tk.Label(marco,text="Salario por día:",font=("Arial",10),bg="#ADD8E6").grid(row=4,column=0,padx=8,pady=5,sticky="w")
        self.salario=tk.Entry(marco,font=("Arial",10),width=25)
        self.salario.grid(row=4,column=1,pady=5)

        tk.Label(marco,text="Días trabajados:",font=("Arial",10),bg="#ADD8E6").grid(row=5,column=0,padx=8,pady=5,sticky="w")
        self.dias=tk.Spinbox(marco,from_=1,to=31,width=5,font=("Arial",10))
        self.dias.delete(0,tk.END)
        self.dias.insert(0,"30")
        self.dias.grid(row=5,column=1,sticky="w",pady=5)

        tk.Label(marco,text="Otros ingresos:",font=("Arial",10),bg="#ADD8E6").grid(row=6,column=0,padx=8,pady=5,sticky="w")
        self.otros=tk.Entry(marco,font=("Arial",10),width=25)
        self.otros.grid(row=6,column=1,pady=5)

        tk.Label(marco,text="Pagos por salud:",font=("Arial",10),bg="#ADD8E6").grid(row=7,column=0,padx=8,pady=5,sticky="w")
        self.salud=tk.Entry(marco,font=("Arial",10),width=25)
        self.salud.grid(row=7,column=1,pady=5)

        tk.Label(marco,text="Aporte pensiones:",font=("Arial",10),bg="#ADD8E6").grid(row=8,column=0,padx=8,pady=5,sticky="w")
        self.pensiones=tk.Entry(marco,font=("Arial",10),width=25)
        self.pensiones.grid(row=8,column=1,pady=5)

        tk.Button(self.ventana,text="Agregar",font=("Arial",10),bg="green",fg="white",command=self.agregar_empleado).pack(side="left",padx=100,pady=15)
        tk.Button(self.ventana,text="Borrar",font=("Arial",10),bg="green",fg="white",command=self.limpiar_campos).pack(side="left",pady=15)

    def limpiar_campos(self):
        self.nombre.delete(0,tk.END)
        self.apellidos.delete(0,tk.END)
        self.salario.delete(0,tk.END)
        self.dias.delete(0,tk.END)
        self.dias.insert(0,"30")
        self.otros.delete(0,tk.END)
        self.salud.delete(0,tk.END)
        self.pensiones.delete(0,tk.END)
        self.cargo.current(0)
        self.genero.set("Masculino")

    def agregar_empleado(self):
        try:
            nombre=self.nombre.get().strip()
            apellidos=self.apellidos.get().strip()

            if not nombre or not apellidos:
                raise ValueError("Ingrese el nombre y los apellidos.")

            salario=float(self.salario.get())
            dias=int(self.dias.get())
            otros=float(self.otros.get())
            salud=float(self.salud.get())
            pensiones=float(self.pensiones.get())

            if dias<1 or dias>31:
                raise ValueError("Los días trabajados deben estar entre 1 y 31.")

            cargo=TipoCargo(self.cargo.get())
            genero=TipoGenero(self.genero.get())

            empleado=Empleado(nombre,apellidos,cargo,genero,salario,dias,otros,salud,pensiones)
            self.lista.agregar_empleado(empleado)

            messagebox.showinfo("Mensaje","El empleado ha sido agregado.")
            self.limpiar_campos()
        except ValueError as error:
            messagebox.showerror("Error",str(error) if str(error) else "Verifique los datos numéricos.")

# Clase VentanaNomina
class VentanaNomina:
    def __init__(self,lista):
        self.lista=lista
        self.ventana=tk.Toplevel()
        self.ventana.title("Nómina de empleados")
        self.ventana.geometry("550x350")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        tk.Label(self.ventana,text="Lista de empleados",font=("Arial",15),bg="#ADD8E6").pack(pady=12)

        marco=tk.Frame(self.ventana)
        marco.pack(padx=15,pady=10,fill="both",expand=True)

        columnas=("nombre","apellidos","sueldo")
        tabla=ttk.Treeview(marco,columns=columnas,show="headings")
        tabla.heading("nombre",text="NOMBRE")
        tabla.heading("apellidos",text="APELLIDOS")
        tabla.heading("sueldo",text="SUELDO")
        tabla.column("nombre",width=140)
        tabla.column("apellidos",width=180)
        tabla.column("sueldo",width=150)
        tabla.pack(fill="both",expand=True)

        for datos in self.lista.obtener_matriz():
            tabla.insert("",tk.END,values=datos)

        total=self.lista.calcular_total_nomina()
        tk.Label(self.ventana,text=f"Total nómina mensual = ${total:,.2f}",font=("Arial",12),bg="#ADD8E6").pack(pady=12)

# Clase VentanaPrincipal
class VentanaPrincipal:
    def __init__(self,ventana):
        self.ventana=ventana
        self.empleados=ListaEmpleados()
        self.ventana.title("Nómina")
        self.ventana.geometry("400x250")
        self.ventana.configure(bg="#ADD8E6")
        self.crear_interfaz()

    def crear_interfaz(self):
        barra=tk.Menu(self.ventana)
        menu=tk.Menu(barra,tearoff=0)
        menu.add_command(label="Agregar empleado",command=self.abrir_agregar)
        menu.add_command(label="Calcular nómina",command=self.abrir_nomina)
        menu.add_separator()
        menu.add_command(label="Guardar archivo",command=self.guardar_archivo)
        barra.add_cascade(label="Menú",menu=menu)
        self.ventana.config(menu=barra)

        tk.Label(self.ventana,text="Sistema de nómina",font=("Arial",18),bg="#ADD8E6").pack(pady=35)
        tk.Label(self.ventana,text="Seleccione una opción en el menú superior.",font=("Arial",11),bg="#ADD8E6").pack(pady=10)

    def abrir_agregar(self):
        VentanaAgregarEmpleado(self.empleados)

    def abrir_nomina(self):
        if not self.empleados.lista:
            messagebox.showwarning("Aviso","No hay empleados registrados.")
            return
        VentanaNomina(self.empleados)

    def guardar_archivo(self):
        if not self.empleados.lista:
            messagebox.showwarning("Aviso","No hay empleados para guardar.")
            return

        directorio=filedialog.askdirectory(title="Seleccione la carpeta donde guardar la nómina")

        if directorio:
            ruta=os.path.join(directorio,"Nómina.txt")
            try:
                with open(ruta,"w",encoding="utf-8") as archivo:
                    archivo.write(self.empleados.convertir_texto())
                messagebox.showinfo("Mensaje",f"El archivo Nómina.txt se ha creado en:\n{directorio}")
            except OSError as error:
                messagebox.showerror("Error",f"No se pudo guardar el archivo:\n{error}")

def principal():
    ventana=tk.Tk()
    VentanaPrincipal(ventana)
    ventana.mainloop()

principal()
