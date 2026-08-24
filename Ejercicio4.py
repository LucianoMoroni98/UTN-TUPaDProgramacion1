
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
intentos_forzar = 0
intentos_hackear = 0

agente = input("Ingrese su nombre agente: ")

while not(agente.isalpha()):
    agente = input("Error solo letras: ")

print(f"Hola Agente Secreto {agente} necesitamos abrir la bóveda que contiene una bomba impuesta por el enemigo, NO TENEMOS TIEMPO, el futuro del parlamento está en sus manos, Suerte")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    print(f"""////////////////////////
Analizando datos....

Energia Agente: {energia}
Tiempo regresivo bomba: {tiempo}
Cerraduras que debe abrir: {cerraduras_abiertas}/3
Código Panel: {codigo_parcial}""")
    if alarma == True:
        print("Alarma: Encendida")
    else:
        print("Alarma: Apagada")
    print("""////////////////////////
¿Qué desea hacer Agente?
1. Forzar cerradura (costo: -20 energia, -2 tiempo)
2. Hackear panel (costo: -10 energia, -3 tiempo)
3. Descansar (costo: +15 energia (máx 100), -1 tiempo)
""")

    opcion = input("Elige una opcion (1-2-3): ")
    while not(opcion.isdigit()):
        opcion = input("Error solo opciones válidas (1-2-3): ") 
    
    if opcion == "1":
        if intentos_forzar < 2:
            print("Forzando cerradura...")
            cerraduras_abiertas += 1
            print("¡Se abrió una cerradura!")
        elif intentos_forzar == 2:
            print("La cerradura se trabó ¡ALARMA ENCENDIDA!")
            alarma = True
        else:
            print("La cerradura está trabada y la alarma está encendida, DESE PRISA AGENTE")
        
        energia -= 20
        tiempo -= 2
        intentos_forzar += 1
        
        if energia < 40 and alarma == False:
            print("¡Energía baja! Riesgo de activacion de Alarma")
            opcion_alarma = input("No debe dejar que se active la Alarma, elija un número (1-2-3) para no activarla: ")
            while not (opcion_alarma.isdigit()):
                opcion_alarma = input("Error, solo opciones válidas (1-2-3): ")
            
            if opcion_alarma == "3":
                alarma = True
                print("Número equivocado ¡ALARMA ENCENDIDA!")
            elif opcion_alarma == "1" or opcion_alarma == "2":
                print("Número correcto alarma no activada")
                cerraduras_abiertas += 1
                print("¡Se abrió una cerradura!")
            else:
                print("Error, solo opciones válidas (1-2-3)")
    
    elif opcion == "2":
        print("Hackeando panel...")
        intentos_forzar = 0
        energia -= 10
        tiempo -= 3
        letras = ["M", "I", "L", "A", "N", "E", "S", "A"]
        if intentos_hackear == 0:
            for x in range (4):
                codigo_parcial += letras [x]
                print(f"Caracter {x+1}/8: Código Parcial: {codigo_parcial}")
            intentos_hackear += 1
            print("Hackeo realizado..")
        elif intentos_hackear == 1:
            for x in range (4):
                codigo_parcial += letras [x+4]
                print(f"Caracter {x+5}/8: Código Parcial: {codigo_parcial}")
            intentos_hackear += 1
            print("Hackeo completado..")    
            if len (codigo_parcial) >=8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                print("¡Se abrió una cerradura!")
        else:
            print(f"Código completado, Código:{codigo_parcial}")
        
        
    
    elif opcion == "3":
        print("Descansando....")
        intentos_forzar = 0
        tiempo -= 1
        energia += 15
        if energia > 100:
            energia = 100
        
        if alarma == True:
            energia -= 10
            print("Alarma encendida -10 Energia")
    else:
        print("Error solo opciones válidas (1-2-3)")
    
    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        print("SISTEMA BLOQUEADO, NO SE PUEDE ABRIR LA BOVEDA, NO LO HAS LOGRADO AGENTE")
        break

if cerraduras_abiertas >= 3:
    print("LA BOVEDA SE ABRIÓ, NOS HAS SALVADO AGENTE!!")
elif tiempo <= 0:
    print("TE HAS QUEDADO SIN TIEMPO AGENTE, NO LO HAS LOGRADO")
elif energia <= 0:
    print("TE HAS QUEDADO SIN ENERGIA AGENTE, NO LO HAS LOGRADO")
else:
    print("SISTEMA BLOQUEADO, NO SE PUEDE ABRIR LA BOVEDA, NO LO HAS LOGRADO AGENTE")
