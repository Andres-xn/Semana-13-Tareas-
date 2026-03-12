import tkinter as tk
from tkinter import messagebox

# ============================================
# Aplicación GUI básica con Tkinter
# Autor: Andres Andachi

class AplicacionGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor Básico de Datos")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # Título principal
        self.label_titulo = tk.Label(
            root,
            text="Aplicación GUI Básica",
            font=("Arial", 16, "bold")
        )
        self.label_titulo.pack(pady=10)

        # Etiqueta para el campo de texto
        self.label_ingreso = tk.Label(
            root,
            text="Ingrese un dato:"
        )
        self.label_ingreso.pack()

        # Campo de texto
        self.entry_dato = tk.Entry(root, width=40, font=("Arial", 12))
        self.entry_dato.pack(pady=5)

        # Frame para botones
        self.frame_botones = tk.Frame(root)
        self.frame_botones.pack(pady=10)

        # Botón Agregar
        self.btn_agregar = tk.Button(
            self.frame_botones,
            text="Agregar",
            width=15,
            command=self.agregar_dato
        )
        self.btn_agregar.grid(row=0, column=0, padx=5)

        # Botón Limpiar campo
        self.btn_limpiar_campo = tk.Button(
            self.frame_botones,
            text="Limpiar Campo",
            width=15,
            command=self.limpiar_campo
        )
        self.btn_limpiar_campo.grid(row=0, column=1, padx=5)

        # Botón Eliminar seleccionado
        self.btn_eliminar = tk.Button(
            self.frame_botones,
            text="Eliminar Seleccionado",
            width=18,
            command=self.eliminar_seleccionado
        )
        self.btn_eliminar.grid(row=0, column=2, padx=5)

        # Etiqueta para la lista
        self.label_lista = tk.Label(
            root,
            text="Datos ingresados:"
        )
        self.label_lista.pack(pady=5)

        # Lista para mostrar datos
        self.listbox_datos = tk.Listbox(root, width=50, height=12, font=("Arial", 11))
        self.listbox_datos.pack(pady=5)

        # Asociar tecla Enter al evento de agregar
        self.entry_dato.bind("<Return>", self.agregar_dato_evento)

    def agregar_dato(self):
        """
        Agrega el texto escrito en el campo Entry al Listbox.
        Verifica que no esté vacío.
        """
        dato = self.entry_dato.get().strip()

        if dato == "":
            messagebox.showwarning("Advertencia", "Por favor, ingrese un dato.")
        else:
            self.listbox_datos.insert(tk.END, dato)
            self.entry_dato.delete(0, tk.END)
            self.entry_dato.focus()

    def agregar_dato_evento(self, event):
        """
        Permite agregar un dato presionando la tecla Enter.
        """
        self.agregar_dato()

    def limpiar_campo(self):
        """
        Limpia únicamente el campo de texto.
        """
        self.entry_dato.delete(0, tk.END)
        self.entry_dato.focus()

    def eliminar_seleccionado(self):
        """
        Elimina el elemento seleccionado en la lista.
        Si no hay selección, muestra un mensaje.
        """
        seleccion = self.listbox_datos.curselection()

        if not seleccion:
            messagebox.showinfo("Información", "Seleccione un elemento de la lista para eliminar.")
        else:
            self.listbox_datos.delete(seleccion)

# Programa principal
if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionGUI(root)
    root.mainloop()