from datetime import datetime, timedelta


#EJERCICIO 2
#-------------------------------------------------#

# from EjercicioDos.colaborador import Colaborador
# from EjercicioDos.franja import Franja
# from EjercicioDos.plan_semanal import PlanSemanal
# from EjercicioDos.politica_turno import TurnoFlexible

# def demostrar_ejercicio_2():
#     print("\n================================================")
#     print("  DEMOSTRACIÓN EJERCICIO 2: TURNOS CAFETERÍA  ")
#     print("================================================\n")
    
#     # 1. Crear colaboradores
#     ana = Colaborador("C01", "Ana", 20, "manana")
#     juan = Colaborador("C02", "Juan", 30, "tarde")
#     maria = Colaborador("C03", "María", 40, "indistinto")
    
#     # 2. Definir franjas horarias
#     franjas = [
#         Franja("Lunes", "08:00", "12:00"),
#         Franja("Lunes", "12:00", "16:00"),
#         Franja("Martes", "09:00", "13:00"),
#         Franja("Martes", "13:00", "17:00"),
#     ]
    
#     # 3. Generar el plan
#     plan = PlanSemanal("Semana 42", franjas, [ana, juan, maria])
#     politica_flexible = TurnoFlexible()
#     plan.generar_plan(politica_flexible)
    
#     # 4. Mostrar resultado
#     plan.mostrar_plan()


#EJERCICIO 3
#-------------------------------------------------# 

# from EjercicioTres.canchas_y_reserva import Cancha, Reserva
# from EjercicioTres.politica_cancelacion import CancelacionFlexible, CancelacionEstricta


# def demostrar_ejercicio_3():
#     print("\n=============================================")
#     print("  DEMOSTRACIÓN EJERCICIO 3: CANCHAS VECINALES ")
#     print("=============================================\n")

#     # 1. Crear cancha y políticas
#     cancha_futbol = Cancha("F01", "Cancha de Fútbol Principal")
#     politica_flex = CancelacionFlexible()
#     politica_estricta = CancelacionEstricta()
    
#     # 2. Crear y confirmar reservas
#     try:
#         # Reserva en día de semana, horario diurno
#         reserva1 = Reserva("R001", cancha_futbol, "Equipo A", datetime.now() + timedelta(days=2, hours=4), datetime.now() + timedelta(days=2, hours=5))
#         reserva1.cotizar_y_confirmar()
#         print(f"Reserva {reserva1.id_reserva} confirmada por ${reserva1.importe}.")

#         # Reserva en fin de semana
#         reserva2 = Reserva("R002", cancha_futbol, "Equipo B", datetime(2025, 10, 18, 15, 0), datetime(2025, 10, 18, 16, 0)) # Sábado
#         reserva2.cotizar_y_confirmar()
#         print(f"Reserva {reserva2.id_reserva} confirmada por ${reserva2.importe}.")

#         # Intento de reserva con solapamiento
#         reserva_solapada = Reserva("R003", cancha_futbol, "Equipo C", datetime(2025, 10, 18, 15, 30), datetime(2025, 10, 18, 16, 30))
#         reserva_solapada.cotizar_y_confirmar()

#     except ValueError as e:
#         print(f"Error esperado al reservar: {e}")

#     # 3. Cancelar una reserva
#     print("\n--- Cancelando reservas ---")
#     reserva1.cancelar(politica_estricta)
#     print(f"Reserva {reserva1.id_reserva} ahora en estado '{reserva1.estado}'.")
#     print(reserva1.historial_eventos[-1]['detalle'])




# if __name__ == "__main__":
    
    # demostrar_ejercicio_2()
    # demostrar_ejercicio_3()


    