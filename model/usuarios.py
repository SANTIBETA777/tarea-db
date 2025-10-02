from model.database import db

class UsuariosModel:
    def guardar(self, nombre, correo, contrasena, rol, fecha_creacion):
        query = "INSERT INTO usuarios (nombre, correo, contrasena, rol, fecha_creacion) VALUES (%s, %s, %s, %s, %s)"
        return db.execute_query(query, (nombre, correo, contrasena, rol, fecha_creacion))

    def actualizar(self, usuario_id, nombre, correo, contrasena, rol, fecha_creacion):
        query = "UPDATE usuarios SET nombre=%s, correo=%s, contrasena=%s, rol=%s, fecha_creacion=%s WHERE id=%s"
        params = (nombre, correo, contrasena, rol, fecha_creacion, usuario_id)
        return db.execute_query(query, params)

    def eliminar(self, usuario_id):
        query = "DELETE FROM usuarios WHERE id=%s"
        return db.execute_query(query, (usuario_id,))

    def obtener_todos(self):
        query = "SELECT id, nombre, correo, contrasena, rol, fecha_creacion FROM usuarios"
        return db.fetch_all(query)
