from model.clientes import ClientesModel
from view.clientes_view import ClientesView
from tkinter import messagebox

class ClientesController:
    def __init__(self, parent):
        self.model = ClientesModel()
        self.view = ClientesView(parent, ["ID", "Nombre", "Correo", "Teléfono"])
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
        correo = campos[2].get()
        telefono = campos[3].get()
        if not nombre or not correo:
            messagebox.showwarning("Validación", "Nombre y correo son obligatorios.")
            return
        if self.model.guardar(nombre, correo, telefono):
            messagebox.showinfo("Éxito", "Cliente guardado correctamente")
            self.view.limpiar_formulario()

    def actualizar(self):
        campos = self.view.entries
        cliente_id = campos[0].get()
        if not cliente_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
            return
        if self.model.actualizar(cliente_id, campos[1].get(), campos[2].get(), campos[3].get()):
            messagebox.showinfo("Éxito", "Cliente actualizado correctamente")
            self.view.limpiar_formulario()

    def eliminar(self):
        campos = self.view.entries
        cliente_id = campos[0].get()
        if not cliente_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
            return
        if self.model.eliminar(cliente_id):
            messagebox.showinfo("Éxito", "Cliente eliminado correctamente")
            self.view.limpiar_formulario()

    def ver_tabla(self):
        datos = self.model.obtener_todos()
        self.view.mostrar_tabla(datos)
