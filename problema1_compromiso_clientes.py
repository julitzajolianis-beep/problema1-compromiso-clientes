
# ============================================================
# PROGRAMA: EVALUACION DEL NIVEL DE COMPROMISO DE SESIONES
# Curso: Fundamentos de Programacion
# Actividad: Fase 5 - Evaluacion Final POA
# Problema 1
#
# Estructura de la matriz:
# [ID del cliente, duracion en segundos, numero de clics]
# Autoria Propia
# Monica Palomino
# ============================================================

# 1. MATRIZ DE DATOS DE LAS SESIONES

sesiones = [
    [101, 240, 12],
    [102, 45, 2],
    [103, 120, 6],
    [104, 200, 5],
    [105, 50, 10],
    [106, 300, 15]
]


# 2. FUNCION PARA CLASIFICAR EL COMPROMISO

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# 3. FUNCION PARA GENERAR EL INFORME

def generar_informe(matriz):

    alto = 0
    medio = 0
    bajo = 0

    print("\n")
    print("=" * 70)
    print("       INFORME DE EVALUACION DEL COMPROMISO DE CLIENTES")
    print("=" * 70)

    print(f"{'ID CLIENTE':<15}{'DURACION':<15}{'CLICS':<12}{'CLASIFICACION'}")
    print("-" * 70)

    for sesion in matriz:

        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        resultado = clasificar_compromiso(duracion, clics)

        if resultado == "Alto":
            alto += 1

        elif resultado == "Medio":
            medio += 1

        else:
            bajo += 1

        print(f"{id_cliente:<15}{duracion:<15}{clics:<12}{resultado}")

    total = len(matriz)

    print("-" * 70)
    print("RESUMEN GENERAL DE RESULTADOS")
    print("-" * 70)

    print("Total de sesiones:", total)
    print("Compromiso Alto:", alto)
    print("Compromiso Medio:", medio)
    print("Compromiso Bajo:", bajo)

    print("\nPORCENTAJES DE COMPROMISO")

    print(f"Alto: {(alto / total) * 100:.2f}%")
    print(f"Medio: {(medio / total) * 100:.2f}%")
    print(f"Bajo: {(bajo / total) * 100:.2f}%")

    print("=" * 70)


# 4. FUNCION PRINCIPAL

def main():

    print("INICIANDO SISTEMA DE EVALUACION...")

    generar_informe(sesiones)


# 5. EJECUCION DEL PROGRAMA

if __name__ == "__main__":
    main()
