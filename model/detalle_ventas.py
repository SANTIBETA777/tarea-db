from model.database import db

class DetalleVentasModel:
    def guardar(self, venta_id, producto_id, cantidad, precio_unitario):
        query = "INSERT INTO detalle_ventas (venta_id, producto_id, cantidad, precio_unitario) VALUES (%s, %s, %s, %s)"
        return db.execute_query(query, (venta_id, producto_id, cantidad, precio_unitario))

    def actualizar(self, detalle_id, venta_id, producto_id, cantidad, precio_unitario):
        query = "UPDATE detalle_ventas SET venta_id=%s, producto_id=%s, cantidad=%s, precio_unitario=%s WHERE id=%s"
        params = (venta_id, producto_id, cantidad, precio_unitario, detalle_id)
        return db.execute_query(query, params)

    def eliminar(self, detalle_id):
        query = "DELETE FROM detalle_ventas WHERE id=%s"
        return db.execute_query(query, (detalle_id,))

    def obtener_todos(self):
        query = "SELECT id, venta_id, producto_id, cantidad, precio_unitario FROM detalle_ventas"
        return db.fetch_all(query)
