# Curso: Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
# Problema 1: Evaluación del nivel de compromiso de sesiones de clientes
#nombre del estudiante: Thalia Maribel Diaz Cuastumal
#grupo: 213022_475
#programa: ingenieria de sistemas
#codigo fuente: autoria propia

def evaluar_sesion(duracion, clics):
  if duracion > 180 and clics > 8:
    return "Alto"
  if duracion < 60 or clics < 3:
    return "Bajo"
  return "Medio"
# Duración de la sesión en segundos y clics
sesiones = [
    ["Cliente 1", 34, 4],
    ["Cliente 2", 340, 10],
    ["Cliente 3", 120, 2],
    ["Cliente 4", 190, 7],
    ["Cliente 5", 75, 1],
]
#informe de compromiso de cada cliente
print("Informe de compromiso:")
for fila in sesiones:
  id_cliente = fila[0]
  nivel = evaluar_sesion(fila[1], fila[2])
  print(id_cliente, "-", nivel)