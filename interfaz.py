
import tkinter as tk
from tkinter import ttk, messagebox

from usuario import Usuario


class VentanaLogin:

    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("Sistema Login")
        self.raiz.geometry("350x260")

        self.var_correo = tk.StringVar()
        self.var_contra = tk.StringVar()

        self._construir_interfaz()

    def _construir_interfaz(self):

        formulario = ttk.LabelFrame(
            self.raiz,
            text="INICIO DE SESION",
            padding=12
        )
        formulario.pack(fill="x", padx=15, pady=12)

        ttk.Label(
            formulario,
            text="Correo Electronico:"
        ).grid(row=0, column=0, padx=6, sticky="w")

        self.txt_correo = ttk.Entry(
            formulario,
            width=28,
            textvariable=self.var_correo
        )
        self.txt_correo.grid(row=0, column=1, padx=5, pady=6)

        ttk.Label(
            formulario,
            text="Contraseña:"
        ).grid(row=1, column=0, padx=12, sticky="w")

        self.txt_contra = ttk.Entry(
            formulario,
            width=28,
            show="*",
            textvariable=self.var_contra
        )
        self.txt_contra.grid(row=1, column=1, padx=5, pady=6)

        ttk.Button(
            formulario,
            text="Aceptar",
            command=self.intentar_ingreso
        ).grid(row=2, column=1, sticky="e", pady=10)

    def intentar_ingreso(self):

        correo = self.var_correo.get().strip()
        contra = self.var_contra.get().strip()

        if correo == "" or contra == "":
            messagebox.showwarning(
                "Dato requerido",
                "Debe introducir el correo y la contraseña."
            )
            return

        # Crear un objeto de la clase Usuario
        usuario = Usuario(correo, contra)

        messagebox.showinfo(
            "Bienvenido",
            f"Datos recibidos correctamente.\n{usuario}"
        )
        