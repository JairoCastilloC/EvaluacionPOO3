
from .franja import Franja
from .colaborador import Colaborador

class TurnoAsignado:
    """Representa la asignación de una franja a un colaborador."""
    def __init__(self, franja: Franja, responsable: Colaborador, marcado_forzado: bool = False):
        self.franja = franja
        self.responsable = responsable
        self.marcado_forzado = marcado_forzado
        self.historial_eventos = []
        self._registrar_evento("asignacion", f"Turno asignado a {responsable.nombre}.")

    @property
    def duracion_horas(self) -> float:
        return self.franja.duracion_horas

    def _registrar_evento(self, tipo: str, detalle: str):
        from datetime import datetime
        self.historial_eventos.append({
            "timestamp": datetime.now(),
            "tipo": tipo,
            "detalle": detalle
        })
