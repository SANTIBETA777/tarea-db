from model.usuarios import UsuariosModel
from view.usuarios_view import UsuariosView
from tkinter import messagebox

class UsuariosController:
    def __init__(self, parent):
        self.model = UsuariosModel()
        self.view = UsuariosView(parent, ["ID", "Nombre", "Correo", "Contrasena", "Rol", "Fecha_Creacion"])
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
        contrasena = campos[3].get()
        rol = campos[4].get()
        fecha_creacion = campos[5].get()
        if not nombre or not correo:
            messagebox.showwarning("Validación", "Nombre y correo son obligatorios.")
            return
        if self.model.guardar(nombre, correo, contrasena, rol, fecha_creacion):
            messagebox.showinfo("Éxito", "Usuario guardado correctamente")
            self.view.limpiar_formulario()

    def actualizar(self):
        campos = self.view.entries
        usuario_id = campos[0].get()
        if not usuario_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para actualizar.")
            return
        if self.model.actualizar(usuario_id, campos[1].get(), campos[2].get(), campos[3].get(), campos[4].get(), campos[5].get()):
            messagebox.showinfo("Éxito", "Usuario actualizado correctamente")
            self.view.limpiar_formulario()

    def eliminar(self):
        campos = self.view.entries
        usuario_id = campos[0].get()
        if not usuario_id:
            messagebox.showwarning("Validación", "Debe ingresar un ID para eliminar.")
            return
        if self.model.eliminar(usuario_id):
            messagebox.showinfo("Éxito", "Usuario eliminado correctamente")
            self.view.limpiar_formulario()

    def ver_tabla(self):
        datos = self.model.obtener_todos()
        self.view.mostrar_tabla(datos)
