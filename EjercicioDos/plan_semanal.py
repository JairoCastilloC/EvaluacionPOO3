from typing import List
from .colaborador import Colaborador
from .franja import Franja
from .turno_asignado import TurnoAsignado
from .politica_turno import PoliticaTurno

class PlanSemanal:
    """Gestiona el plan de turnos para una semana."""
    def __init__(self, semana: str, franjas: List[Franja], colaboradores: List[Colaborador]):
        self.semana = semana
        self.franjas = franjas
        self.colaboradores = colaboradores
        self.turnos_asignados: List[TurnoAsignado] = []
        self.historial_eventos = []

    def generar_plan(self, politica: PoliticaTurno):
        """Genera los turnos usando una política de asignación."""
        self.turnos_asignados = politica.asignar(self.colaboradores, self.franjas)
        self._registrar_evento("generacion", f"Plan generado con política {politica.__class__.__name__}.")

    @property
    def cobertura_porcentaje(self) -> float:
        """Métrica de solo lectura que calcula el porcentaje de franjas cubiertas."""
        if not self.franjas:
            return 100.0
        return (len(self.turnos_asignados) / len(self.franjas)) * 100

    def mostrar_plan(self):
        print(f"\n--- Plan Semanal ({self.semana}) ---")
        print(f"Cobertura: {self.cobertura_porcentaje:.2f}%")
        for turno in sorted(self.turnos_asignados, key=lambda t: (t.franja.dia, t.franja.hora_inicio)):
            forzado_str = " (Forzado)" if turno.marcado_forzado else ""
            print(
                f"Día: {turno.franja.dia}, Franja: {turno.franja.hora_inicio.strftime('%H:%M')}-{turno.franja.hora_fin.strftime('%H:%M')} -> "
                f"Responsable: {turno.responsable.nombre}{forzado_str}"
            )

    def _registrar_evento(self, tipo: str, detalle: str):
        from datetime import datetime
        self.historial_eventos.append({
            "timestamp": datetime.now(),
            "tipo": tipo,
            "detalle": detalle
        })