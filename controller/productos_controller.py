from model.productos import ProductosModel
from view.productos_view import ProductosView
from tkinter import messagebox

class ProductosController:
    def __init__(self, parent):
        self.model = ProductosModel()
        self.view = ProductosView(parent, ["ID", "Nombre", "Descripción", "Precio", "Stock"])
        self._configurar_eventos()

    def _configurar_eventos(self):
        self.view.btn_save.config(command=self.guardar)
        self.view.btn_update.config(command=self.actualizar)
        self.view.btn_delete.config(command=self.eliminar)
        self.view.btn_clear.config(command=self.view.limpiar_formulario)
        self.view.btn_ver.config(command=self.ver_tabla)

    def guardar(self):
        campos = self.view.entries
        nombre = campos[1].get()
        descripcion = campos[2].get()
        precio = campos[3].get()
        stock = campos[4].get()
        if not nombre or not precio:
            messagebox.showwarning("Validación", "Nombre y precio son obligatorios.")
            return
        if self.model.guardar(nombre, descripcion, precio, stock):
            messagebox.showinfo("Éxito", "Producto guardado correctamente")
            self.view.limpiar_formulario()

    def actualizar(self):
        campos = self.view.entries
        producto_id = campos[0].get()
        if not producto_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
            return
        if self.model.actualizar(producto_id, campos[1].get(), campos[2].get(), campos[3].get(), campos[4].get()):
            messagebox.showinfo("Éxito", "Producto actualizado correctamente")
            self.view.limpiar_formulario()

    def eliminar(self):
        campos = self.view.entries
        producto_id = campos[0].get()
        if not producto_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
            return
        if self.model.eliminar(producto_id):
            messagebox.showinfo("Éxito", "Producto eliminado correctamente")
            self.view.limpiar_formulario()

    def ver_tabla(self):
        datos = self.model.obtener_todos()
        self.view.mostrar_tabla(datos)
