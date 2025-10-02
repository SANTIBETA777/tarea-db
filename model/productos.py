from model.database import db

class ProductosModel:
    def guardar(self, nombre, descripcion, precio, stock):
        query = "INSERT INTO productos (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)"
        return db.execute_query(query, (nombre, descripcion, precio, stock))

    def actualizar(self, producto_id, nombre, descripcion, precio, stock):
        query = "UPDATE productos SET nombre=%s, descripcion=%s, precio=%s, stock=%s WHERE id=%s"
        params = (nombre, descripcion, precio, stock, producto_id)
        return db.execute_query(query, params)

    def eliminar(self, producto_id):
        query = "DELETE FROM productos WHERE id=%s"
        return db.execute_query(query, (producto_id,))

    def obtener_todos(self):
        query = "SELECT id, nombre, descripcion, precio, stock FROM productos"
        return db.fetch_all(query)
