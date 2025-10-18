

from abc import ABC, abstractmethod
from typing import List
from .colaborador import Colaborador
from .franja import Franja
from .turno_asignado import TurnoAsignado

class PoliticaTurno(ABC):
    """Clase abstracta para definir la estrategia de asignación de turnos."""
    @abstractmethod
    def asignar(self, colaboradores: List[Colaborador], franjas: List[Franja]) -> List[TurnoAsignado]:
        pass

class TurnoFlexible(PoliticaTurno):
    """
    Política que prioriza la preferencia del colaborador.
    Asigna a alguien que rompe su preferencia solo si es estrictamente necesario.
    """
    def asignar(self, colaboradores: List[Colaborador], franjas: List[Franja]) -> List[TurnoAsignado]:
        turnos = []
        horas_asignadas = {c.id_colaborador: 0 for c in colaboradores}

        for franja in sorted(franjas, key=lambda f: f.hora_inicio):
            preferencia_franja = "manana" if franja.hora_inicio.hour < 14 else "tarde"
            
            
            candidatos = sorted(
                [c for c in colaboradores if c.preferencia in [preferencia_franja, "indistinto"]],
                key=lambda c: horas_asignadas[c.id_colaborador]
            )
            
            
            if not candidatos:
                candidatos = sorted(
                    colaboradores,
                    key=lambda c: horas_asignadas[c.id_colaborador]
                )

            asignado = False
            for candidato in candidatos:
                if horas_asignadas[candidato.id_colaborador] + franja.duracion_horas <= candidato.horas_semana_max:
                    forzado = candidato.preferencia != "indistinto" and candidato.preferencia != preferencia_franja
                    
                    turnos.append(TurnoAsignado(franja, candidato, marcado_forzado=forzado))
                    horas_asignadas[candidato.id_colaborador] += franja.duracion_horas
                    asignado = True
                    break
            
            if not asignado:
                print(f"ADVERTENCIA: No se pudo asignar un colaborador a la franja {franja.dia} {franja.hora_inicio}-{franja.hora_fin}")

        return turnos