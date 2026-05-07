def obtener_descuento_curso(asistencia, tramo):
    if asistencia >= 90:
        return 0.24 if tramo in 'AB' else 0.16
    if asistencia >= 75:
        return 0.14 if tramo in 'AB' else 0.10
    return 0.0


def obtener_descuento_certificado(asistencia, tramo):
    return (0.10 if tramo in 'AB' else 0) + (0.05 if asistencia >= 85 else 0)

def calcular_descuentos():
    try:
        asistencia = int(input("Asistencia (0-100): "))
        tramo = input("Tramo (A, B, C, D): ").upper()
    except ValueError:
        print("Error: La asistencia debe ser un número entero.")
        return
    if tramo not in 'ABCD':
        print("Error: El tramo debe ser A, B, C o D.")
        return
    if asistencia < 0 or asistencia > 100:
        print("Error: La asistencia debe estar entre 0 y 100.")
        return

    curso, certificado = 180000, 12000
    dc = obtener_descuento_curso(asistencia, tramo)
    df = obtener_descuento_certificado(asistencia, tramo)
    total_curso = int(curso * (1 - dc))
    total_cert = int(certificado * (1 - df))

    print("\nResumen")
    print("---------------------------")
    print(f"Asistencia:          {asistencia}%")
    print(f"Tramo:               {tramo}")
    print(f"Valor curso:        $ {curso}")
    print(f"Descuento curso:    {int(dc*100):>2}%")
    print(f"Total curso:        $ {total_curso}")
    print("---------------------------")
    print(f"Valor certificado:  $ {certificado}")
    print(f"Descuento certif.:  {int(df*100):>2}%")
    print(f"Total certificado:  $ {total_cert}")

calcular_descuentos()