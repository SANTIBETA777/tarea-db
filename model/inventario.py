from model.database import db

class InventarioModel:
    def guardar(self, producto_id, tipo_movimiento, cantidad, fecha_movimiento):
        query = "INSERT INTO inventario (producto_id, tipo_movimiento, cantidad, fecha_movimiento) VALUES (%s, %s, %s, %s)"
        return db.execute_query(query, (producto_id, tipo_movimiento, cantidad, fecha_movimiento))

    def actualizar(self, inventario_id, producto_id, tipo_movimiento, cantidad, fecha_movimiento):
        query = "UPDATE inventario SET producto_id=%s, tipo_movimiento=%s, cantidad=%s, fecha_movimiento=%s WHERE id=%s"
        params = (producto_id, tipo_movimiento, cantidad, fecha_movimiento, inventario_id)
        return db.execute_query(query, params)

    def eliminar(self, inventario_id):
        query = "DELETE FROM inventario WHERE id=%s"
        return db.execute_query(query, (inventario_id,))

    def obtener_todos(self):
        query = "SELECT id, producto_id, tipo_movimiento, cantidad, fecha_movimiento FROM inventario"
        return db.fetch_all(query)
