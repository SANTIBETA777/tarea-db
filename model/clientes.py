from model.database import db

class ClientesModel:
    def guardar(self, nombre, correo, telefono):
        query = "INSERT INTO clientes (nombre, correo, telefono) VALUES (%s, %s, %s)"
        return db.execute_query(query, (nombre, correo, telefono))

    def actualizar(self, cliente_id, nombre, correo, telefono):
        query = "UPDATE clientes SET nombre=%s, correo=%s, telefono=%s WHERE id=%s"
        params = (nombre, correo, telefono, cliente_id)
        return db.execute_query(query, params)

    def eliminar(self, cliente_id):
        query = "DELETE FROM clientes WHERE id=%s"
        return db.execute_query(query, (cliente_id,))

    def obtener_todos(self):
        query = "SELECT id, nombre, correo, telefono FROM clientes"
        return db.fetch_all(query)
