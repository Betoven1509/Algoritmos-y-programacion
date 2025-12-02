import random

def jugar():
    opciones = ['piedra', 'papel', 'tijeras']
    gana_a = {'piedra': 'tijeras', 'papel': 'piedra', 'tijeras': 'papel'}
    puntuacion_usuario = 0
    puntuacion_cpu = 0
    rondas = 0

    while True:
        eleccion = input("Elige piedra, papel o tijeras (escribe 'salir' para terminar): ").lower().strip()
        if eleccion == 'salir':
            break
        if eleccion not in opciones:
            print("Opción no válida. Intenta de nuevo.")
            continue

        cpu = random.choice(opciones)
        rondas += 1
        print(f"Tú: {eleccion}  —  CPU: {cpu}")

        if eleccion == cpu:
            print("Empate.\n")
        elif gana_a[eleccion] == cpu:
            puntuacion_usuario += 1
            print("Ganaste esta ronda.\n")
        else:
            puntuacion_cpu += 1
            print("La CPU gana esta ronda.\n")

    print(f"Partida finalizada. Rondas jugadas: {rondas}")
    print(f"Puntuación — Tú: {puntuacion_usuario}  CPU: {puntuacion_cpu}")

if __name__ == "__main__":
    jugar()