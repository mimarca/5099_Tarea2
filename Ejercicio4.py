"""
===============================================================================
Ejercicio 4. Juego de adivinar el número
===============================================================================

    Archivo: Ejercicio4.py
-------------------------------------------------------------------------------
    Autor: Miguel Ángel Martínez Campoy
-------------------------------------------------------------------------------
    Comienzo:   16/12/2026
    Fin:        17/12/2026
-------------------------------------------------------------------------------
    Revisiones:

        0.0.0   16/12/2026  Inicial
        0.1.0   17/12/2026  Añadir el mensaje despues del Input de intento
                            Haciendo uso de secuencias de escape:
                                Activar texto en negrita \033[1m
                                Desactivar texto en negrita \033[0m
                                Mover cursor arriba	\033[nA
                                Mover cursor derecha	\033[nC
                                (donde n son unidades: ej 1 linea arriba 1A)
                            Se calcula posición con la cadena INTENTO + INPUT
                            Se hace variable la cadena INTENTO para calcular su
                                longitud y posición dinámicamente. Si cambia el
                                texto, no tienes que estar recalculando.
                            OJO!! : el rango estaba mal (1,101)
===============================================================================
"""
"""Enunciado

Desarrollar un programa en Python que simule el juego de adivinar un número.
El programa tiene un número secreto entre 1 y 100 y el jugador debe introducir
números hasta adivinarlo.
Después de cada intento, el programa debe indicar si el número es:

    • demasiado bajo
    • demasiado alto
    • correcto

Requisitos:

    • Definir el número secreto mediante la variable numero_secreto = 69 .
    • Crear una lista inicialmente vacía, llamada jugadas, para guardar
        los números introducidos, respetando su orden.
    • Antes de pedir cada nuevo número, mostrar la lista de jugadas anteriores.
    • Antes de la primera jugada debe mostrarse [] .
    • Solicitar al usuario, mediante input(), un número entero entre 1 y 100
        en cada intento.
    • Guardar cada número introducido en jugadas , utilizando append().
    • Comparar el intento con el número secreto y mostrar, según corresponda:
        - «Demasiado bajo»
        - «Demasiado alto»
        - «¡Correcto!»
    • Repetir las preguntas con un bucle while hasta que el jugador acierte.
    • Al acertar, mostrar_
        - Número total de intentos
        - Lista completa de jugadas
        - Valoración según el número de intentos

"""
jugadas=[]
jugador_num = 0
numero_secreto = 69

def ask_int_value():
    """
  ┌ HELP ─────────────────────────────────────────────────────────────────────┐
  │                                                                           │
  │  • Entrada con validación de type: int                                    │
  │  • Debes introducir un número entero en el rango {1-100}                  │
  │                                                                           │
  └───────────────────────────────────────────────────────────────────────────┘
    """
    while True:
        try:
            mensaje_intento = f"\n{' '*4}Intento {(len(jugadas)+1)}: "
            # Lo hago variable para calcular su longitud por si cambia texto
            # Tampoco hace falta str: estas haciendo una f-String
            value= input(
                f"{' '*4}¿Puedes adivinarlo?"
                f"{mensaje_intento}")
            posicion_cursor = len(mensaje_intento.strip("\n")) + len(value) + 4
            # Le quitamos el salto de linea que no cuenta en la linea
            # Le sumamos el numero y 4 espacios
            if int(value) in range(1,101):
                return int(value), posicion_cursor
            # Devolvemos tanto el valor com la posicion del cursor, para poder
            #   colocar el mensaje_ayuda después
            else:
                raise ValueError

        except ValueError:
            if value.lower() in ("help","h"):
                # Acceso a DOCSTRING si introduce HELP o H
                print(ask_int_value.__doc__)
            else:
                print (
                    f"{' '*4} {'#'*4}"
                    " ERROR: Debes introducir un número entero entre 1 y 100"
                    )
print(
    f"\n{'*'*80}"
    f"\n{'#### ADIVINA EL NÚMERO SECRETO ####':^80}"
    f"\n{'*'*80}\n"
     f"\n🤔 Estoy pensando en un número entre 1 y 100... {jugadas}\n"
)

while jugador_num != numero_secreto:
    print(f"\n ⓘ  Jugadas Anteriores: {jugadas}\n")

    # Definir variables:
    jugador_num, posicion_cursor = ask_int_value()
    # (jugador_num es valor introducido / posicion_cursor donde metemos mensaje)
    jugadas.append(jugador_num)

    if jugador_num == numero_secreto:
        mensaje_ayuda= "🏆 ¡LO HICISTE! 🏆"
        print(f"\033[1A\033[{posicion_cursor}C\033[1m{mensaje_ayuda}\033[0m")
        break
    elif jugador_num < numero_secreto:
        mensaje_ayuda= " → ¡Demasiado BAJO! 🥴"
        print(f"\033[1A\033[{posicion_cursor}C\033[1m{mensaje_ayuda}\033[0m")
        print(f"\n{' '*4}Mi número es mayor que el tuyo...")
    else:
        mensaje_ayuda= " → ¡Demasiado ALTO! 🥴"
        print(f"\033[1A\033[{posicion_cursor}C\033[1m{mensaje_ayuda}\033[0m")
        print(f"\n{' '*4}¡Te has pasado!")


# Mensaje de ayuda a continuación de la entrada
print(
    f"\n{' ¡¡¡ LO CONSEGUISTE !!! ':✧^80}\n"
    f"\n{' VALORACION ':_^80}\n"
)
if len(jugadas) in range(4):
    if len(jugadas) == 1:
        print(
            f"\n{' '*4}¡¡¡ INCREIBLE !!!\n"
            f"\n{' '*4}¡Has acertado en UN ÚNICO intento 😮!"
            f"\n{' '*4}¡¡ Vaya !!... ¿Te ha tocado la cesta de Navidad?... 🤓\n"
            f"\n{' '*4}Tu número de la suerte es el {jugadas[0]}, "
            f"¡Buena elección!\n"
        )
    else:
        print(
            f"\n{' '*4}¡INCREIBLE!\n"
            f"\n{' '*4}¡Has acertado en {len(jugadas)} intentos 😎!\n"
            f"\n{' '*4}Éstas han sido tus jugadas: {jugadas}\n"
        )
elif len(jugadas) in range(7):
    print(
        f"\n{' '*4}¡Muy Bien!\n"
        f"\n{' '*4}¡Has acertado en {len(jugadas)} intentos 😏!\n"
        f"\n{' '*4}Éstas han sido tus jugadas: {jugadas}\n"
    )
elif len(jugadas) in range(11):
    print(
        f"\n{' '*4}¡Bien!\n"
        f"\n{' '*4}¡Has acertado en {len(jugadas)} intentos 😗!\n"
        f"\n{' '*4}Éstas han sido tus jugadas: {jugadas}\n"
)
else:
    print(
        f"\n{' '*4}A base de insistir, hasta el azar se rinde."
        f"¡Sigue prácticando! 🙃\n"
        f"\n{' '*4}Has acertado en {len(jugadas)} intentos\n"
        f"\n{' '*4}Éstas han sido tus jugadas: {jugadas}\n"
    )


