from model.inventario import InventarioModel
from view.inventario_view import InventarioView
from tkinter import messagebox

class InventarioController:
    def __init__(self, parent):
        self.model = InventarioModel()
        self.view = InventarioView(parent, ["ID", "Producto_ID", "Tipo_Movimiento", "Cantidad", "Fecha_Movimiento"])
        self._configurar_eventos()

    def _configurar_eventos(self):
        self.view.btn_save.config(command=self.guardar)
        self.view.btn_update.config(command=self.actualizar)
        self.view.btn_delete.config(command=self.eliminar)
        self.view.btn_clear.config(command=self.view.limpiar_formulario)
        self.view.btn_ver.config(command=self.ver_tabla)

    def guardar(self):
        campos = self.view.entries
        producto_id = campos[1].get()
        tipo_movimiento = campos[2].get()
        cantidad = campos[3].get()
        fecha_movimiento = campos[4].get()
        if not producto_id or not tipo_movimiento:
            messagebox.showwarning("Validación", "Producto_ID y Tipo_Movimiento son obligatorios.")
            return
        if self.model.guardar(producto_id, tipo_movimiento, cantidad, fecha_movimiento):
            messagebox.showinfo("Éxito", "Inventario guardado correctamente")
            self.view.limpiar_formulario()

    def actualizar(self):
        campos = self.view.entries
        inventario_id = campos[0].get()
        if not inventario_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
            return
        if self.model.actualizar(inventario_id, campos[1].get(), campos[2].get(), campos[3].get(), campos[4].get()):
            messagebox.showinfo("Éxito", "Inventario actualizado correctamente")
            self.view.limpiar_formulario()

    def eliminar(self):
        campos = self.view.entries
        inventario_id = campos[0].get()
        if not inventario_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
            return
        if self.model.eliminar(inventario_id):
            messagebox.showinfo("Éxito", "Inventario eliminado correctamente")
            self.view.limpiar_formulario()

    def ver_tabla(self):
        datos = self.model.obtener_todos()
        self.view.mostrar_tabla(datos)
