# Programa: Evaluación de horas trabajadas y clasificación de jornada
# Problema 5 - Fase 5

# Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
equipo_trabajo = [
    ["Laura", 8, 8, 8, 8, 8],
    ["Diego", 9, 9, 8, 8, 8],
    ["Camila", 7, 8, 7, 7, 7],
    ["Mateo", 8, 9, 8, 8, 8]
]


def evaluar_horas_semanales(registro_recurso):
    # Extraemos el nombre y la lista con las horas de los 5 días
    nombre = registro_recurso[0]
    horas_dias = registro_recurso[1:]

    # Sumamos las horas trabajadas en la semana
    total_horas = 0
    for horas in horas_dias:
        total_horas = total_horas + horas

    # Clasificamos la jornada según el límite de 40 horas
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


# Recorremos cada persona en la matriz y mostramos su resultado
print("=== REPORTE DE HORAS SEMANALES ===")
for persona in equipo_trabajo:
    nombre, total, jornada = evaluar_horas_semanales(persona)
    print(f"Recurso: {nombre} | Total horas: {total} | Jornada: {jornada}")