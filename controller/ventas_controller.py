from model.ventas import VentasModel
from view.ventas_view import VentasView
from tkinter import messagebox

class VentasController:
    def __init__(self, parent):
        self.model = VentasModel()
        self.view = VentasView(parent, ["ID", "Cliente_ID", "fecha_venta", "Total"])
        self._configurar_eventos()

    def _configurar_eventos(self):
        self.view.btn_save.config(command=self.guardar)
        self.view.btn_update.config(command=self.actualizar)
        self.view.btn_delete.config(command=self.eliminar)
        self.view.btn_clear.config(command=self.view.limpiar_formulario)
        self.view.btn_ver.config(command=self.ver_tabla)

    def guardar(self):
        campos = self.view.entries
        cliente_id = campos[1].get()
        fecha_venta = campos[2].get()
        total = campos[3].get()
        if not cliente_id or not fecha_venta:
            messagebox.showwarning("Validación", "Cliente_ID y fecha_venta son obligatorios.")
            return
        if self.model.guardar(cliente_id, fecha_venta, total):
            messagebox.showinfo("Éxito", "Venta guardada correctamente")
            self.view.limpiar_formulario()

    def actualizar(self):
        campos = self.view.entries
        venta_id = campos[0].get()
        if not venta_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
            return
        if self.model.actualizar(venta_id, campos[1].get(), campos[2].get(), campos[3].get()):
            messagebox.showinfo("Éxito", "Venta actualizada correctamente")
            self.view.limpiar_formulario()

    def eliminar(self):
        campos = self.view.entries
        venta_id = campos[0].get()
        if not venta_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
            return
        if self.model.eliminar(venta_id):
            messagebox.showinfo("Éxito", "Venta eliminada correctamente")
            self.view.limpiar_formulario()

    def ver_tabla(self):
        datos = self.model.obtener_todos()
        self.view.mostrar_tabla(datos)
