"""
Práctica 04 - Análisis Estático
Versión refactorizada del Libro Diario.
"""


class LibroDiario:
    """Clase que gestiona un libro diario contable."""

    def __init__(self):
        """Inicializa el libro diario con una lista vacía de transacciones."""
        self.transacciones = []

    def agregar(self, fecha, descripcion, monto, tipo):
        """
        Agrega una transacción al libro diario.
        """
        self.transacciones.append(
            {
                "fecha": fecha,
                "descripcion": descripcion,
                "monto": monto,
                "tipo": tipo,
            }
        )

    def resumen(self):
        """Calcula el total de ingresos y egresos."""
        ingresos = 0
        egresos = 0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == "ingreso":
                ingresos += transaccion["monto"]
            else:
                egresos += transaccion["monto"]

        return {
            "total_ingresos": ingresos,
            "total_egresos": egresos,
        }
