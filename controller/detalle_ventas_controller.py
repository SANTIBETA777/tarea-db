from model.detalle_ventas import DetalleVentasModel
from view.detalle_ventas_view import DetalleVentasView
from tkinter import messagebox

class DetalleVentasController:
    def __init__(self, parent):
        self.model = DetalleVentasModel()
        self.view = DetalleVentasView(parent, ["ID", "Venta_ID", "Producto_ID", "Cantidad", "Precio_Unitario"])
        self._configurar_eventos()

    def _configurar_eventos(self):
        self.view.btn_save.config(command=self.guardar)
        self.view.btn_update.config(command=self.actualizar)
        self.view.btn_delete.config(command=self.eliminar)
        self.view.btn_clear.config(command=self.view.limpiar_formulario)
        self.view.btn_ver.config(command=self.ver_tabla)

    def guardar(self):
        campos = self.view.entries
        venta_id = campos[1].get()
        producto_id = campos[2].get()
        cantidad = campos[3].get()
        precio_unitario = campos[4].get()
        if not venta_id or not producto_id:
            messagebox.showwarning("Validación", "Venta_ID y Producto_ID son obligatorios.")
            return
        if self.model.guardar(venta_id, producto_id, cantidad, precio_unitario):
            messagebox.showinfo("Éxito", "Detalle de venta guardado correctamente")
            self.view.limpiar_formulario()

    def actualizar(self):
        campos = self.view.entries
        detalle_id = campos[0].get()
        if not detalle_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
            return
        if self.model.actualizar(detalle_id, campos[1].get(), campos[2].get(), campos[3].get(), campos[4].get()):
            messagebox.showinfo("Éxito", "Detalle de venta actualizado correctamente")
            self.view.limpiar_formulario()

    def eliminar(self):
        campos = self.view.entries
        detalle_id = campos[0].get()
        if not detalle_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
            return
        if self.model.eliminar(detalle_id):
            messagebox.showinfo("Éxito", "Detalle de venta eliminado correctamente")
            self.view.limpiar_formulario()

    def ver_tabla(self):
        datos = self.model.obtener_todos()
        self.view.mostrar_tabla(datos)
