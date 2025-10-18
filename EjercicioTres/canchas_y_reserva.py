from datetime import datetime, timedelta
from typing import List, Optional
from .tarifa import Tarifa, obtener_tarifa_aplicable
from .politica_cancelacion import PoliticaCancelacion

class Cancha:
    """Representa una cancha que se puede reservar."""
    def __init__(self, id_cancha: str, nombre: str):
        self.id_cancha = id_cancha
        self.nombre = nombre
        self.reservas: List['Reserva'] = []

    def agregar_reserva(self, reserva: 'Reserva'):
        
        for r in self.reservas:
            if r.estado not in ["cancelada", "no_show"]:
                if reserva.inicio < r.fin and r.inicio < reserva.fin:
                    raise ValueError(f"Conflicto de horario en la cancha {self.nombre}.")
        self.reservas.append(reserva)

class Reserva:
    """Modela una reserva de una cancha."""
    def __init__(self, id_reserva: str, cancha: Cancha, cliente: str, inicio: datetime, fin: datetime):
        self.id_reserva = id_reserva
        self.cancha = cancha
        self.cliente = cliente
        self.inicio = inicio
        self.fin = fin
        self._estado = "creada"
        self._importe = 0.0
        self._desglose_tarifa = ""
        self.historial_eventos = []
        self._registrar_evento("creacion", "Reserva creada.")

    @property
    def estado(self): return self._estado
    @property
    def importe(self): return self._importe

    def cotizar_y_confirmar(self):
        if self._estado != "creada":
            raise PermissionError("Solo se puede confirmar una reserva creada.")
        
        tarifa_aplicable = obtener_tarifa_aplicable(self.inicio)
        calculo = tarifa_aplicable.calcular_importe(self.inicio, self.fin)
        
        self._importe = calculo["total"]
        self._desglose_tarifa = calculo["desglose"]
        self._estado = "confirmada"
        self._registrar_evento("confirmada", f"Importe: ${self._importe} ({self._desglose_tarifa})")

      
        self.cancha.agregar_reserva(self)

    def cancelar(self, politica: PoliticaCancelacion):
        if self._estado != "confirmada":
            raise PermissionError("Solo se pueden cancelar reservas confirmadas.")

        horas_previas = (self.inicio - datetime.now()).total_seconds() / 3600
        penalizacion = politica.calcular_penalizacion(horas_previas, self._importe)
        
        self._estado = "cancelada"
        self._registrar_evento("cancelada", f"Cancelada con política {politica.__class__.__name__}. Penalización: ${penalizacion}")

    def _registrar_evento(self, tipo: str, detalle: str):
        self.historial_eventos.append({"timestamp": datetime.now(), "tipo": tipo, "detalle": detalle})