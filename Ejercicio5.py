
vida_gladiador = int(100)
vida_enemigo = int(100)
pociones_vida = int(3)
ataque_pesado = int(15)
ataque_enemigo = int(12)
turno_gladiador = True

print("SOLO LOS VALIENTES TRIUNFAN EN LA ARENA DEL COLISEO, ¿TIENES LA VALENTIA DE SALIR VICTORIOSO ANTE LOS OJOS DEL EMPERADOR?")
gladiador = input("¿Cúal es su nombre Gladiador?: ")

while not (gladiador.isalpha()):
    gladiador = input("Error solo letras: ")

print(f"El nombre de {gladiador} será vitoreado cuando salgas con vida de esta arena y te ganarás tu LIBERTAD")

print("""
Deberas luchar contra el ENEMIGO MAS FEROZ de toda Roma

INICIA LA BATALLA
""")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"""
{gladiador} (Vida: {vida_gladiador}) vs Enemigo (Vida: {vida_enemigo}) / Pociones: {pociones_vida})

Elige una acción:
1. Ataque Pesado
2. Ráfaga Veloz
3. Curar""")
    
    opcion = input("Accion: ")
    while not (opcion.isdigit()):
        opcion = input("Error solo opcion válida (1-2-3): ")

    if opcion == "1":
        print("El público se emociona ante la fuerza de tu ATAQUE PESADO")
        if vida_enemigo < 20:
            vida_enemigo -= (ataque_pesado*1.5)
            print(f"GOLPE CONECTADO POR {ataque_pesado*1.5}")
        else:
            vida_enemigo -= ataque_pesado
            print(f"GOLPE CONECTADO POR {ataque_pesado}")
    elif opcion == "2":
        print("Impresionaste al Emperador con la velocidad de tu RAFAGA VELOZ""")
        for x in range (3):
            vida_enemigo -= 5
            print("Golpe Conectado por 5")
    elif opcion == "3":
        if pociones_vida > 0:
            vida_gladiador += 30
            pociones_vida -= 1
            if vida_gladiador > 100:
                vida_gladiador = 100
            print("Has tomado una poción te recuperas +30 de vida")
        else:
            print("No te quedan más pociones ¡PELEA!")
    else:
        print("Error solo opciones válidas (1-2-3)")
    
    if vida_enemigo > 0:
        print("""
El Enemigo es fuerte y no se rinde, TE PEGA UN BUEN GOLPE
-12 DE VIDA
""")
        vida_gladiador -= 12

    if vida_gladiador < 10:
        print("ESTAS HERIDO, DEFIENDETE")
    
if vida_gladiador > 0:
    print("HAS VENCIDO!! TE GANASTE EL FAVOR DEL EMPERADOR, EL ACLAMO DE LA GENTE Y TU LIBERTAD")
elif vida_enemigo > 0:
    print("HAS SIDO DERROTADO, HAS DESHONRADO AL EMPERADOR Y EL ENEMIGO SE GANA EL ACLAMO DE LA GENTE")