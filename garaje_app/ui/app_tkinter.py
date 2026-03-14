# ui/app_tkinter.py

import tkinter as tk
from tkinter import ttk, messagebox
from servicios.garaje_servicio import GarajeServicio


class AppTk:

    def __init__(self):

        # Ventana principal
        self.root = tk.Tk()
        self.root.title("Sistema Básico de Gestión de Garaje")
        self.root.geometry("600x400")

        # Servicio
        self.servicio = GarajeServicio()

        self.crear_interfaz()

    # -------------------------
    # INTERFAZ
    # -------------------------
    def crear_interfaz(self):

        titulo = tk.Label(
            self.root,
            text="Registro de Vehículos",
            font=("Arial", 16, "bold")
        )
        titulo.pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        # Placa
        tk.Label(frame, text="Placa").grid(row=0, column=0, padx=5, pady=5)
        self.txt_placa = tk.Entry(frame)
        self.txt_placa.grid(row=0, column=1)

        # Marca
        tk.Label(frame, text="Marca").grid(row=1, column=0, padx=5, pady=5)
        self.txt_marca = tk.Entry(frame)
        self.txt_marca.grid(row=1, column=1)

        # Propietario
        tk.Label(frame, text="Propietario").grid(row=2, column=0, padx=5, pady=5)
        self.txt_propietario = tk.Entry(frame)
        self.txt_propietario.grid(row=2, column=1)

        # Botones
        frame_btn = tk.Frame(self.root)
        frame_btn.pack(pady=10)

        tk.Button(
            frame_btn,
            text="➕Agregar Vehículo", 
            bg="#3641E2", fg="white",
            command=self.agregar_vehiculo
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            frame_btn,
            text="🧹Limpiar",
            bg="#D33636", fg="white",

            command=self.limpiar_campos
        ).grid(row=0, column=1, padx=10)

        # Tabla
        self.tabla = ttk.Treeview(
            self.root,
            columns=("Placa", "Marca", "Propietario"),
            show="headings"
        )

        self.tabla.heading("Placa", text="🏧Placa")
        self.tabla.heading("Marca", text="🚗Marca")
        self.tabla.heading("Propietario", text="👤Propietario")

        self.tabla.pack(fill="both", expand=True, padx=10, pady=10)

    # -------------------------
    # EVENTOS
    # -------------------------
    def agregar_vehiculo(self):

        placa = self.txt_placa.get()
        marca = self.txt_marca.get()
        propietario = self.txt_propietario.get()

        if not placa or not marca or not propietario:
            messagebox.showwarning("Aviso", "Complete todos los campos")
            return

        self.servicio.agregar_vehiculo(placa, marca, propietario)

        self.actualizar_tabla()
        self.limpiar_campos()

    def actualizar_tabla(self):

        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for vehiculo in self.servicio.obtener_vehiculos():
            self.tabla.insert("", tk.END, values=vehiculo.obtener_datos())

    def limpiar_campos(self):
        self.txt_placa.delete(0, tk.END)
        self.txt_marca.delete(0, tk.END)
        self.txt_propietario.delete(0, tk.END)

    # Método requerido por main.py
    def run(self):
        self.root.mainloop()