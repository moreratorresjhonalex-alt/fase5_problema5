# =====================================================
# FASE 5 - EVALUACIÓN FINAL POA — PROBLEMA 5
# Curso: Fundamentos de Programación (213022)
# Estudiante: Jhon Alex Morera
# Grupo: 213022_1177
# Fecha: 27 de noviembre de 2026
# =====================================================

# --------------------------
# MÓDULO 1: Calcular Total de Horas
# Recibe las horas de cada día de la semana
# Devuelve la suma total
# --------------------------
def calcular_total_horas(lunes, martes, miercoles, jueves, viernes):
    total = lunes + martes + miercoles + jueves + viernes
    return total


def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"



matriz_recursos = [
    ["Carlos Pérez",   8, 8, 8, 8, 8],
    ["Ana Gómez",      9, 9, 8, 9, 9],
    ["Luis Ramírez",   7, 8, 7, 8, 7],
    ["Marta Ruiz",     8, 9, 8, 8, 9]
]


print("=" * 65)
print("       INFORME DE HORAS TRABAJADAS — JORNADA SEMANAL")
print("=" * 65)
print(f"{'Recurso':<18} {'Total Horas':<14} {'Clasificación':<20}")
print("-" * 65)

for fila in matriz_recursos:
    nombre = fila[0]
    lunes = fila[1]
    martes = fila[2]
    miercoles = fila[3]
    jueves = fila[4]
    viernes = fila[5]
    
   
    total = calcular_total_horas(lunes, martes, miercoles, jueves, viernes)
    tipo_jornada = clasificar_jornada(total)
    
    
    print(f"{nombre:<18} {total:<14} {tipo_jornada:<20}")

print("=" * 65)
print(" Proceso finalizado exitosamente.")
