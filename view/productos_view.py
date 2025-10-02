import tkinter as tk
from tkinter import ttk, messagebox

class ProductosView:
    def __init__(self, parent, campos):
        self.frame = tk.Frame(parent)
        self.frame.pack(fill="both", expand=True)
        self.campos = campos
        self.entries = []
        self._crear_formulario()
        self._crear_botones()
        self._crear_tabla()

    def _crear_formulario(self):
        form_frame = tk.Frame(self.frame)
        form_frame.pack(pady=8, padx=20, anchor="w")
        for i, campo in enumerate(self.campos):
            tk.Label(form_frame, text=f"{campo}:").grid(row=i, column=0, sticky="w", pady=4)
            entry = tk.Entry(form_frame, width=28)
            entry.grid(row=i, column=1, pady=4)
            self.entries.append(entry)

    def _crear_botones(self):
        self.button_frame = tk.Frame(self.frame)
        self.button_frame.pack(pady=10)
        self.btn_save = tk.Button(self.button_frame, text="Guardar", width=12, bg="#4CAF50", fg="white")
        self.btn_save.pack(side=tk.LEFT, padx=5)
        self.btn_update = tk.Button(self.button_frame, text="Actualizar", width=12, bg="#2196F3", fg="white")
        self.btn_update.pack(side=tk.LEFT, padx=5)
        self.btn_delete = tk.Button(self.button_frame, text="Eliminar", width=12, bg="#f44336", fg="white")
        self.btn_delete.pack(side=tk.LEFT, padx=5)
        self.btn_clear = tk.Button(self.button_frame, text="Limpiar", width=12, bg="#FF9800", fg="white")
        self.btn_clear.pack(side=tk.LEFT, padx=5)
        self.btn_ver = tk.Button(self.button_frame, text="Ver Base de Datos", width=15, bg="#2196F3", fg="white")
        self.btn_ver.pack(side=tk.LEFT, padx=5)

    def _crear_tabla(self):
        self.tree = ttk.Treeview(self.frame, columns=self.campos, show="headings")
        for campo in self.campos:
            self.tree.heading(campo, text=campo)
            self.tree.column(campo, width=120)
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

    def limpiar_formulario(self):
        for entry in self.entries:
            entry.delete(0, tk.END)

    def mostrar_tabla(self, datos):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for d in datos:
            self.tree.insert("", tk.END, values=d)
