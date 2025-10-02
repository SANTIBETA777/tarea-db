from model.database import db

class VentasModel:
    def guardar(self, cliente_id, fecha_venta, total):
        query = "INSERT INTO ventas (cliente_id, fecha_venta, total) VALUES (%s, %s, %s)"
        return db.execute_query(query, (cliente_id, fecha_venta, total))

    def actualizar(self, venta_id, cliente_id, fecha_venta, total):
        query = "UPDATE ventas SET cliente_id=%s, fecha_venta=%s, total=%s WHERE id=%s"
        params = (cliente_id, fecha_venta, total, venta_id)
        return db.execute_query(query, params)

    def eliminar(self, venta_id):
        query = "DELETE FROM ventas WHERE id=%s"
        return db.execute_query(query, (venta_id,))

    def obtener_todos(self):
        query = "SELECT id, cliente_id, fecha_venta, total FROM ventas"
        return db.fetch_all(query)
