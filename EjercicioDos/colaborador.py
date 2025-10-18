from typing import List, Dict, Any

class Colaborador:
    """Representa a un miembro del personal elegible para turnos."""
    def __init__(self, id_colaborador: str, nombre: str, horas_semana_max: int, preferencia: str):
        if not id_colaborador or not nombre or horas_semana_max <= 0:
            raise ValueError("Datos del colaborador inválidos.")
        if preferencia not in ["manana", "tarde", "indistinto"]:
            raise ValueError("Preferencia no válida.")

        self.id_colaborador = id_colaborador
        self.nombre = nombre
        self.horas_semana_max = horas_semana_max
        self.preferencia = preferencia
        self.no_disponible: List[Dict[str, Any]] = [] 
        self.historial_eventos: List[Dict[str, Any]] = []

    def agregar_indisponibilidad(self, dia: str, hora_inicio: str, hora_fin: str):
        """Añade un bloque de tiempo en el que el colaborador no está disponible."""
        self.no_disponible.append({"dia": dia, "inicio": hora_inicio, "fin": hora_fin})
        self._registrar_evento("disponibilidad", f"Bloque no disponible añadido para el {dia} de {hora_inicio} a {hora_fin}.")

    def _registrar_evento(self, tipo: str, detalle: str):
        """Método privado para la trazabilidad de eventos."""
        from datetime import datetime
        self.historial_eventos.append({
            "timestamp": datetime.now(),
            "tipo": tipo,
            "detalle": detalle
        })
