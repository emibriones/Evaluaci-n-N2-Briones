from random import randint

def juego_adivinanza():
    try:
        num1 = int(input("Ingrese el límite inferior del rango: "))
        num2 = int(input("Ingrese el límite superior del rango: "))
    except ValueError:
        print("Error: Debe ingresar números enteros.")
        return

    if num1 >= num2:
        print("Error: El primer número debe ser menor que el segundo.")
        return

    numero = randint(num1, num2)
    numero_ajustado = (numero // 3) * 3

    if numero_ajustado < num1:
        numero_ajustado = num1

    print(f"\nTienes 3 intentos para adivinar el número.\n")

    intentos = []
    for intento_num in range(1, 4):
        try:
            adivinanza = int(input(f"Intento {intento_num}: Adivina el número: "))
        except ValueError:
            print("Error: Debes ingresar un número entero.")
            return

        intentos.append(adivinanza)

        if adivinanza == numero_ajustado:
            print("Felicitaciones, pudiste adivinar.")
            return

        if adivinanza < numero_ajustado:
            print("El número a adivinar es mayor.")
        else:
            print("El número a adivinar es menor.")

        if intento_num == 2:
            distancia1 = abs(intentos[0] - numero_ajustado)
            distancia2 = abs(intentos[1] - numero_ajustado)
            if distancia1 < distancia2:
                print(f"Pista: Tu primer intento ({intentos[0]}) estuvo más cerca.")
            elif distancia2 < distancia1:
                print(f"Pista: Tu segundo intento ({intentos[1]}) estuvo más cerca.")
            else:
                print("Pista: Ambos intentos estuvieron igual de cerca.")

    print(f"Perdiste. El número era {numero_ajustado}.")

juego_adivinanza()
