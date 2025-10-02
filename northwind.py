<<<<<<< HEAD
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error

# CONFIGURACIÓN DE BASE DE DATOS 
DATABASE_CONFIG = {
    'host': 'localhost',      
    'user': 'root',           
    'password': '',           
    'database': 'sistema_comercial'   
}

# CLASE DE CONEXIÓN A BASE DE DATOS
class DatabaseConnection:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                port=3306,
                user=self.user,
                password=self.password,
                database=self.database
            )
            self.cursor = self.connection.cursor()
            return True
        except Error as e:
            messagebox.showerror("Error de Conexión", f"Error al conectar con la base de datos: {e}")
            return False

    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def execute_query(self, query, params=None):
        try:
            if self.connection is None or not self.connection.is_connected():
                if not self.connect():
                    return False
            self.cursor.execute(query, params or ())
            self.connection.commit()
            return True
        except Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al ejecutar consulta: {e}")
            return False

    def fetch_all(self, query, params=None):
        try:
            if self.connection is None or not self.connection.is_connected():
                if not self.connect():
                    return []
            self.cursor.execute(query, params or ())
            return self.cursor.fetchall()
        except Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al obtener datos: {e}")
            return []

# Conexión global
db = DatabaseConnection(**DATABASE_CONFIG)

# FUNCIONES CRUD PARA PRODUCTOS

def guardar_producto():
    campos = entries["Productos"]
    nombre = campos[1].get()
    descripcion = campos[2].get()
    precio = campos[3].get()
    stock = campos[4].get()

    if not nombre or not precio:
        messagebox.showwarning("Validación", "Nombre y precio son obligatorios.")
        return

    query = "INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)"
    if db.execute_query(query, (nombre, descripcion, precio, stock)):
        messagebox.showinfo("Éxito", "Producto guardado correctamente")
        limpiar_formulario()



def actualizar_producto():
    campos = entries["Productos"]
    producto_id = campos[0].get()
    if not producto_id:
        messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
        return

    query = "UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s"
    params = (
        campos[1].get(),
        campos[2].get(),
        campos[3].get(),
        campos[4].get(),
        producto_id
    )
    if db.execute_query(query, params):
        messagebox.showinfo("Éxito", "Producto actualizado correctamente")
        limpiar_formulario()



def eliminar_producto():
    campos = entries["Productos"]
    producto_id = campos[0].get()
    if not producto_id:
        messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
        return

    query = "DELETE FROM productos WHERE id=%s"
    if db.execute_query(query, (producto_id,)):
        messagebox.showinfo("Éxito", "Producto eliminado correctamente")
        limpiar_formulario()



def limpiar_formulario():
    for entry in entries["Productos"]:
        entry.delete(0, tk.END)

# INTERFAZ TKINTER


# --- NUEVA INTERFAZ CON PESTAÑAS POR MÓDULO ---
root = tk.Tk()
root.title("Sistema Comercial")
root.geometry("800x500")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

modulos = [
    {"nombre": "Productos", "campos": ["ID", "Nombre", "Descripción", "Precio", "Stock"], "tabla": "productos"},
    {"nombre": "Clientes", "campos": ["ID", "Nombre", "Correo", "Teléfono"], "tabla": "clientes"},
    {"nombre": "Detalles Ventas", "campos": ["ID", "Venta_ID", "Producto_ID", "Cantidad", "Precio_Unitario"], "tabla": "detalle_ventas"},
    {"nombre": "Inventario", "campos": ["ID", "Producto_ID", "Tipo_Movimiento", "Cantidad", "Fecha_Movimiento"], "tabla": "inventario"},
    {"nombre": "Usuarios", "campos": ["ID", "Nombre", "Correo", "Contrasena", "Rol", "Fecha_Creacion"], "tabla": "usuarios"},
    {"nombre": "Ventas", "campos": ["ID", "Cliente_ID", "  fecha_venta", "Total"], "tabla": "ventas"},
]

tabs = {}
entries = {}
trees = {}

def limpiar_campos(modulo):
    for entry in entries[modulo]:
        entry.delete(0, tk.END)


# Función para limpiar tildes de los nombres de columna
import unicodedata
def limpiar_columna(col):
    col = col.replace('ID','id')
    col = unicodedata.normalize('NFKD', col).encode('ASCII', 'ignore').decode('ASCII')
    return col.lower()

def mostrar_tabla(modulo, campos, tabla):
    tree = trees[modulo]
    for row in tree.get_children():
        tree.delete(row)
    query = f"SELECT {', '.join([limpiar_columna(c) for c in campos])} FROM {tabla}"
    datos = db.fetch_all(query)
    for d in datos:
        tree.insert("", tk.END, values=d)

for mod in modulos:
    tab = tk.Frame(notebook)
    notebook.add(tab, text=mod["nombre"])
    tabs[mod["nombre"]] = tab

    # Título
    titulo = tk.Label(tab, text=f"Gestión de {mod['nombre']}", font=("Arial", 15, "bold"), fg="blue")
    titulo.pack(pady=8)

    # Formulario
    form_frame = tk.Frame(tab)
    form_frame.pack(pady=8, padx=20, anchor="w")
    entries[mod["nombre"]] = []
    for i, campo in enumerate(mod["campos"]):
        tk.Label(form_frame, text=f"{campo}:").grid(row=i, column=0, sticky="w", pady=4)
        entry = tk.Entry(form_frame, width=28)
        entry.grid(row=i, column=1, pady=4)
        entries[mod["nombre"]].append(entry)

    # Botones CRUD y Ver Base de Datos
    button_frame = tk.Frame(tab)
    button_frame.pack(pady=10)

    # Botones CRUD (solo funcional para productos, el resto son ejemplo)

    # --- Funciones CRUD para cada módulo ---

    def guardar_generico(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        def f():
            valores = [e.get() for e in entries[modulo]]
            if any(not v for v in valores[1:]):
                messagebox.showwarning("Validación", "Todos los campos excepto ID son obligatorios.")
                return
            columnas = [limpiar_columna(c) for c in campos[1:]]
            query = f"INSERT INTO {tabla} ({', '.join(columnas)}) VALUES ({', '.join(['%s']*(len(campos)-1))})"
            if db.execute_query(query, tuple(valores[1:])):
                messagebox.showinfo("Éxito", f"{modulo} guardado correctamente")
                limpiar_campos(modulo)
        return f

    def actualizar_generico(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        def f():
            valores = [e.get() for e in entries[modulo]]
            if not valores[0]:
                messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
                return
            columnas = [limpiar_columna(c) for c in campos[1:]]
            columna_id = limpiar_columna(campos[0])
            query = f"UPDATE {tabla} SET {', '.join([f'{col}=%s' for col in columnas])} WHERE {columna_id}=%s"
            params = tuple(valores[1:] + [valores[0]])
            if db.execute_query(query, params):
                messagebox.showinfo("Éxito", f"{modulo} actualizado correctamente")
                limpiar_campos(modulo)
        return f

    def eliminar_generico(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        def f():
            valores = [e.get() for e in entries[modulo]]
            if not valores[0]:
                messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
                return
            columna_id = limpiar_columna(campos[0])
            query = f"DELETE FROM {tabla} WHERE {columna_id}=%s"
            if db.execute_query(query, (valores[0],)):
                messagebox.showinfo("Éxito", f"{modulo} eliminado correctamente")
                limpiar_campos(modulo)
        return f

    # Botones CRUD funcionales para todos los módulos
    btn_save = tk.Button(button_frame, text="Guardar", bg="#4CAF50", fg="white", width=12,
        command=guardar_producto if mod["nombre"]=="Productos" else guardar_generico())
    btn_save.pack(side=tk.LEFT, padx=5)
    btn_update = tk.Button(button_frame, text="Actualizar", bg="#2196F3", fg="white", width=12,
        command=actualizar_producto if mod["nombre"]=="Productos" else actualizar_generico())
    btn_update.pack(side=tk.LEFT, padx=5)
    btn_delete = tk.Button(button_frame, text="Eliminar", bg="#f44336", fg="white", width=12,
        command=eliminar_producto if mod["nombre"]=="Productos" else eliminar_generico())
    btn_delete.pack(side=tk.LEFT, padx=5)
    btn_clear = tk.Button(button_frame, text="Limpiar", bg="#FF9800", fg="white", width=12,
        command=limpiar_formulario if mod["nombre"]=="Productos" else lambda m=mod["nombre"]: limpiar_campos(m))
    btn_clear.pack(side=tk.LEFT, padx=5)

    # Botón Ver Base de Datos
    def crear_mostrar(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        return lambda: mostrar_tabla(modulo, campos, tabla)
    btn_ver = tk.Button(button_frame, text="Ver Base de Datos", bg="#2196F3", fg="white", width=15, command=crear_mostrar())
    btn_ver.pack(side=tk.LEFT, padx=5)

    # Tabla Treeview
    tree = ttk.Treeview(tab, columns=mod["campos"], show="headings")
    for campo in mod["campos"]:
        tree.heading(campo, text=campo)
        tree.column(campo, width=120)
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    trees[mod["nombre"]] = tree

root.mainloop()
=======
import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from mysql.connector import Error

# CONFIGURACIÓN DE BASE DE DATOS 
DATABASE_CONFIG = {
    'host': 'localhost',      
    'user': 'root',           
    'password': '',           
    'database': 'sistema_comercial'   
}

# CLASE DE CONEXIÓN A BASE DE DATOS
class DatabaseConnection:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                port=3306,
                user=self.user,
                password=self.password,
                database=self.database
            )
            self.cursor = self.connection.cursor()
            return True
        except Error as e:
            messagebox.showerror("Error de Conexión", f"Error al conectar con la base de datos: {e}")
            return False

    def disconnect(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def execute_query(self, query, params=None):
        try:
            if self.connection is None or not self.connection.is_connected():
                if not self.connect():
                    return False
            self.cursor.execute(query, params or ())
            self.connection.commit()
            return True
        except Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al ejecutar consulta: {e}")
            return False

    def fetch_all(self, query, params=None):
        try:
            if self.connection is None or not self.connection.is_connected():
                if not self.connect():
                    return []
            self.cursor.execute(query, params or ())
            return self.cursor.fetchall()
        except Error as e:
            messagebox.showerror("Error de Base de Datos", f"Error al obtener datos: {e}")
            return []

# Conexión global
db = DatabaseConnection(**DATABASE_CONFIG)

# FUNCIONES CRUD PARA PRODUCTOS

def guardar_producto():
    campos = entries["Productos"]
    nombre = campos[1].get()
    descripcion = campos[2].get()
    precio = campos[3].get()
    stock = campos[4].get()

    if not nombre or not precio:
        messagebox.showwarning("Validación", "Nombre y precio son obligatorios.")
        return

    query = "INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)"
    if db.execute_query(query, (nombre, descripcion, precio, stock)):
        messagebox.showinfo("Éxito", "Producto guardado correctamente")
        limpiar_formulario()



def actualizar_producto():
    campos = entries["Productos"]
    producto_id = campos[0].get()
    if not producto_id:
        messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
        return

    query = "UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s"
    params = (
        campos[1].get(),
        campos[2].get(),
        campos[3].get(),
        campos[4].get(),
        producto_id
    )
    if db.execute_query(query, params):
        messagebox.showinfo("Éxito", "Producto actualizado correctamente")
        limpiar_formulario()



def eliminar_producto():
    campos = entries["Productos"]
    producto_id = campos[0].get()
    if not producto_id:
        messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
        return

    query = "DELETE FROM productos WHERE id=%s"
    if db.execute_query(query, (producto_id,)):
        messagebox.showinfo("Éxito", "Producto eliminado correctamente")
        limpiar_formulario()



def limpiar_formulario():
    for entry in entries["Productos"]:
        entry.delete(0, tk.END)

# INTERFAZ TKINTER


# --- NUEVA INTERFAZ CON PESTAÑAS POR MÓDULO ---
root = tk.Tk()
root.title("Sistema Comercial")
root.geometry("800x500")

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True)

modulos = [
    {"nombre": "Productos", "campos": ["ID", "Nombre", "Descripción", "Precio", "Stock"], "tabla": "productos"},
    {"nombre": "Clientes", "campos": ["ID", "Nombre", "Correo", "Teléfono"], "tabla": "clientes"},
    {"nombre": "Detalles Ventas", "campos": ["ID", "Venta_ID", "Producto_ID", "Cantidad", "Precio_Unitario"], "tabla": "detalle_ventas"},
    {"nombre": "Inventario", "campos": ["ID", "Producto_ID", "Tipo_Movimiento", "Cantidad", "Fecha_Movimiento"], "tabla": "inventario"},
    {"nombre": "Usuarios", "campos": ["ID", "Nombre", "Correo", "Contrasena", "Rol", "Fecha_Creacion"], "tabla": "usuarios"},
    {"nombre": "Ventas", "campos": ["ID", "Cliente_ID", "  fecha_venta", "Total"], "tabla": "ventas"},
]

tabs = {}
entries = {}
trees = {}

def limpiar_campos(modulo):
    for entry in entries[modulo]:
        entry.delete(0, tk.END)


# Función para limpiar tildes de los nombres de columna
import unicodedata
def limpiar_columna(col):
    col = col.replace('ID','id')
    col = unicodedata.normalize('NFKD', col).encode('ASCII', 'ignore').decode('ASCII')
    return col.lower()

def mostrar_tabla(modulo, campos, tabla):
    tree = trees[modulo]
    for row in tree.get_children():
        tree.delete(row)
    query = f"SELECT {', '.join([limpiar_columna(c) for c in campos])} FROM {tabla}"
    datos = db.fetch_all(query)
    for d in datos:
        tree.insert("", tk.END, values=d)

for mod in modulos:
    tab = tk.Frame(notebook)
    notebook.add(tab, text=mod["nombre"])
    tabs[mod["nombre"]] = tab

    # Título
    titulo = tk.Label(tab, text=f"Gestión de {mod['nombre']}", font=("Arial", 15, "bold"), fg="blue")
    titulo.pack(pady=8)

    # Formulario
    form_frame = tk.Frame(tab)
    form_frame.pack(pady=8, padx=20, anchor="w")
    entries[mod["nombre"]] = []
    for i, campo in enumerate(mod["campos"]):
        tk.Label(form_frame, text=f"{campo}:").grid(row=i, column=0, sticky="w", pady=4)
        entry = tk.Entry(form_frame, width=28)
        entry.grid(row=i, column=1, pady=4)
        entries[mod["nombre"]].append(entry)

    # Botones CRUD y Ver Base de Datos
    button_frame = tk.Frame(tab)
    button_frame.pack(pady=10)

    # Botones CRUD (solo funcional para productos, el resto son ejemplo)

    # --- Funciones CRUD para cada módulo ---

    def guardar_generico(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        def f():
            valores = [e.get() for e in entries[modulo]]
            if any(not v for v in valores[1:]):
                messagebox.showwarning("Validación", "Todos los campos excepto ID son obligatorios.")
                return
            columnas = [limpiar_columna(c) for c in campos[1:]]
            query = f"INSERT INTO {tabla} ({', '.join(columnas)}) VALUES ({', '.join(['%s']*(len(campos)-1))})"
            if db.execute_query(query, tuple(valores[1:])):
                messagebox.showinfo("Éxito", f"{modulo} guardado correctamente")
                limpiar_campos(modulo)
        return f

    def actualizar_generico(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        def f():
            valores = [e.get() for e in entries[modulo]]
            if not valores[0]:
                messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
                return
            columnas = [limpiar_columna(c) for c in campos[1:]]
            columna_id = limpiar_columna(campos[0])
            query = f"UPDATE {tabla} SET {', '.join([f'{col}=%s' for col in columnas])} WHERE {columna_id}=%s"
            params = tuple(valores[1:] + [valores[0]])
            if db.execute_query(query, params):
                messagebox.showinfo("Éxito", f"{modulo} actualizado correctamente")
                limpiar_campos(modulo)
        return f

    def eliminar_generico(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        def f():
            valores = [e.get() for e in entries[modulo]]
            if not valores[0]:
                messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
                return
            columna_id = limpiar_columna(campos[0])
            query = f"DELETE FROM {tabla} WHERE {columna_id}=%s"
            if db.execute_query(query, (valores[0],)):
                messagebox.showinfo("Éxito", f"{modulo} eliminado correctamente")
                limpiar_campos(modulo)
        return f

    # Botones CRUD funcionales para todos los módulos
    btn_save = tk.Button(button_frame, text="Guardar", bg="#4CAF50", fg="white", width=12,
        command=guardar_producto if mod["nombre"]=="Productos" else guardar_generico())
    btn_save.pack(side=tk.LEFT, padx=5)
    btn_update = tk.Button(button_frame, text="Actualizar", bg="#2196F3", fg="white", width=12,
        command=actualizar_producto if mod["nombre"]=="Productos" else actualizar_generico())
    btn_update.pack(side=tk.LEFT, padx=5)
    btn_delete = tk.Button(button_frame, text="Eliminar", bg="#f44336", fg="white", width=12,
        command=eliminar_producto if mod["nombre"]=="Productos" else eliminar_generico())
    btn_delete.pack(side=tk.LEFT, padx=5)
    btn_clear = tk.Button(button_frame, text="Limpiar", bg="#FF9800", fg="white", width=12,
        command=limpiar_formulario if mod["nombre"]=="Productos" else lambda m=mod["nombre"]: limpiar_campos(m))
    btn_clear.pack(side=tk.LEFT, padx=5)

    # Botón Ver Base de Datos
    def crear_mostrar(modulo=mod["nombre"], campos=mod["campos"], tabla=mod["tabla"]):
        return lambda: mostrar_tabla(modulo, campos, tabla)
    btn_ver = tk.Button(button_frame, text="Ver Base de Datos", bg="#2196F3", fg="white", width=15, command=crear_mostrar())
    btn_ver.pack(side=tk.LEFT, padx=5)

    # Tabla Treeview
    tree = ttk.Treeview(tab, columns=mod["campos"], show="headings")
    for campo in mod["campos"]:
        tree.heading(campo, text=campo)
        tree.column(campo, width=120)
    tree.pack(fill="both", expand=True, padx=10, pady=10)
    trees[mod["nombre"]] = tree

root.mainloop()
>>>>>>> master
