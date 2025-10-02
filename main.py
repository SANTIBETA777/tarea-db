# main.py
# Archivo principal para iniciar la aplicación MVC

import model
import tkinter as tk
from controller.productos_controller import ProductosController
from controller.clientes_controller import ClientesController
from controller.detalle_ventas_controller import DetalleVentasController
from controller.inventario_controller import InventarioController
from controller.usuarios_controller import UsuariosController
from controller.ventas_controller import VentasController

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Sistema Comercial - MVC")
    root.geometry("800x500")

    # Crear pestañas para cada módulo
    from tkinter import ttk
    notebook = ttk.Notebook(root)
    notebook.pack(fill="both", expand=True)

    # Productos
    tab_productos = tk.Frame(notebook)
    notebook.add(tab_productos, text="Productos")
    productos_controller = ProductosController(tab_productos)

    # Clientes
    tab_clientes = tk.Frame(notebook)
    notebook.add(tab_clientes, text="Clientes")
    clientes_controller = ClientesController(tab_clientes)

    # Detalle Ventas
    tab_detalle_ventas = tk.Frame(notebook)
    notebook.add(tab_detalle_ventas, text="Detalle Ventas")
    detalle_ventas_controller = DetalleVentasController(tab_detalle_ventas)

    # Inventario
    tab_inventario = tk.Frame(notebook)
    notebook.add(tab_inventario, text="Inventario")
    inventario_controller = InventarioController(tab_inventario)

    # Usuarios
    tab_usuarios = tk.Frame(notebook)
    notebook.add(tab_usuarios, text="Usuarios")
    usuarios_controller = UsuariosController(tab_usuarios)

    # Ventas
    tab_ventas = tk.Frame(notebook)
    notebook.add(tab_ventas, text="Ventas")
    ventas_controller = VentasController(tab_ventas)

    root.mainloop()
