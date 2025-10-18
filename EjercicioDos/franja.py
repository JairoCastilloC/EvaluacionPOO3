
from datetime import datetime, time

class Franja:
    """Define un bloque horario a cubrir en un día específico."""
    def __init__(self, dia: str, hora_inicio: str, hora_fin: str):
        self.dia = dia
        self.hora_inicio = time.fromisoformat(hora_inicio)
        self.hora_fin = time.fromisoformat(hora_fin)

        if self.hora_inicio >= self.hora_fin:
            raise ValueError("La hora de inicio debe ser anterior a la hora de fin.")

    @property
    def duracion_horas(self) -> float:
        """Calcula la duración de la franja en horas."""
        delta = datetime.combine(datetime.min, self.hora_fin) - datetime.combine(datetime.min, self.hora_inicio)
        return delta.total_seconds() / 3600