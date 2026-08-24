
lunes1 = lunes2 = lunes3 = lunes4 = ""
martes1 = martes2 = martes3 = ""

operador = input("Operador: ")
while not (operador.isalpha()):
    operador = input("Error (solo letras) Operador: ")

print(f"""Turnos

1. Reservar turno
2. Cancelar turno (por nombre)
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
""")

opcion = input("Elija una opción: ")

while opcion != "5":
    if not (opcion.isdigit()):
        print("Elija una opción válida (1-2-3-4-5)")
    elif opcion == "1":
        if (lunes1 and lunes2 and lunes3 and lunes4 and martes1 and martes2 and martes3) != "":
            print("No hay turnos disponibles")
        else:
            dia = input("Elija un día (1=Lunes 2=Martes): ")
            while not (dia.isdigit()):
                dia = input("Elija una opción válida (1=Lunes 2=Martes): ")
            if dia == "1":
                print("Día Lunes")
                if (lunes1 and lunes2 and lunes3 and lunes4) != "":
                    print("No hay turnos disponibles este día")
                else:
                    paciente = input("Nombre del paciente: ")
                    while not (paciente.isalpha()):
                        paciente = input("Error (solo letras) Nombre del paciente: ")
                    if paciente in (lunes1, lunes2, lunes3, lunes4):
                        print(f"Paciente {paciente} ya registrado este día")
                    elif lunes1 == "":
                        lunes1 = paciente
                        print(f"{paciente} registrado/a en el 1er Turno")
                    elif lunes2 == "":
                        lunes2 = paciente
                        print(f"{paciente} registrado/a en el 2do Turno")
                    elif lunes3 == "":
                        lunes3 = paciente
                        print(f"{paciente} registrado/a en el 3er Turno")
                    elif lunes4 == "":
                        lunes4 = paciente
                        print(f"{paciente} registrado/a en el 4to Turno")
            elif dia == "2":
                print("Día Martes")
                if (martes1 and martes2 and martes3) != "":
                    print("No hay turnos disponibles este día")
                else:
                    paciente = input("Nombre del paciente: ")
                    while not (paciente.isalpha()):
                        paciente = input("Error (solo letras) Nombre del paciente: ")
                    if paciente in (martes1, martes2, martes3):
                        print(f"Paciente {paciente} ya está registrado este día")
                    elif martes1 == "":
                        martes1 = paciente
                        print(f"{paciente} registrado/a en el 1er Turno")
                    elif martes2 == "":
                        martes2 = paciente
                        print(f"{paciente} registrado/a en el 2do Turno")
                    elif martes3 == "":
                        martes3 = paciente
                        print(f"{paciente} registrado/a en el 3er Turno")
            else:
                dia = input("Elija una opción válida (1=Lunes 2=Martes): ")
    elif opcion == "2":
            if (lunes1 or lunes2 or lunes3 or lunes4 or martes1 or martes2 or martes3) == "":
                print("No hay turnos registrados")
            else:
                dia = input("Elija un día (1=Lunes 2=Martes): ")
                while not (dia.isdigit()):
                    dia = input("Elija una opción válida (1=Lunes 2=Martes): ")
                if dia == "1":
                    print("Día Lunes")
                    if (lunes1 or lunes2 or lunes3 or lunes4) == "":
                        print("No hay turnos registrados este día")
                    else:
                        paciente = input("Nombre del paciente: ")
                        while not (paciente.isalpha()):
                            paciente = input("Error (solo letras) Nombre del paciente: ")
                        if lunes1 == paciente:
                            lunes1 = ""
                            print(f"1er turno del día Lunes cancelado")
                        elif lunes2 == paciente:
                            lunes2 = ""
                            print(f"2do turno del día Lunes cancelado")
                        elif lunes3 == paciente:
                            lunes3 = ""
                            print(f"3er turno del día Lunes cancelado")
                        elif lunes4 == paciente:
                            lunes4 = ""
                            print(f"4to turno del día Lunes cancelado")
                        else:
                            print(f"{paciente} no está registrado")
                elif dia == "2":
                    print("Día Martes")
                    if (martes1 or martes2 or martes3) == "":
                        print("No hay turnos registrados este día")
                    else:
                        paciente = input("Nombre del paciente: ")
                        while not (paciente.isalpha()):
                            paciente = input("Error (solo letras) Nombre del paciente: ")
                        if martes1 == paciente:
                            martes1 = ""
                            print(f"1er turno del día Martes cancelado")
                        elif martes2 == paciente:
                            martes2 = ""
                            print(f"2do turno del día Martes cancelado")
                        elif martes3 == paciente:
                            martes3 = ""
                            print(f"3er turno del día Martes cancelado")
                        else:
                            print(f"{paciente} no está registrado")
                else:
                    dia = input("Elija una opción válida (1=Lunes 2=Martes): ")
    elif opcion == "3":
        print("Día Lunes")
        if lunes1 == "":
            print("1er Turno: Libre")
        else:
            print(f"1er Turno: {lunes1}")
        if lunes2 == "":
            print("2do Turno: Libre")
        else:
            print(f"2do Turno: {lunes2}")
        if lunes3 == "":
            print("3er Turno: Libre")
        else:
            print(f"3er Turno: {lunes3}")
        if lunes4 == "":
            print("4to Turno: Libre")
        else:
            print(f"4to Turno: {lunes4}")
        print("Día Martes")
        if martes1 == "":
            print("1er Turno: Libre")
        else:
            print(f"1er Turno: {martes1}")
        if martes2 == "":
            print("2do Turno: Libre")
        else:
            print(f"2do Turno: {martes2}")
        if martes3 == "":
            print("3er Turno: Libre")
        else:
            print(f"3er Turno: {martes3}")            


    elif opcion == "4":
        cant_lunes = 0
        cant_martes = 0

        if lunes1 != "":
            cant_lunes+=1
        if lunes2 != "":
            cant_lunes+=1
        if lunes3 != "":
            cant_lunes+=1
        if lunes4 != "":
            cant_lunes+=1 
        if martes1 != "":
            cant_martes+=1
        if martes2 != "":
            cant_martes+=1
        if martes3 != "":
            cant_martes+=1

        print(f"""Turnos Lunes: Disponibles {4 - cant_lunes} Ocupados {cant_lunes}
Turnos Martes: Disponibles {3 - cant_martes} Ocupados {cant_martes}
""")
        if cant_lunes > cant_martes:
            print("Día Lunes tiene mas turnos")
        elif cant_martes < cant_lunes:
            print("Día Martes tiene mas turnos")
        else:
            print("Misma cantidad de turnos en los dos días")





    
    else:
        print("Elija una opción válida (1-2-3-4-5)")

    print(f"""
Turnos
Operador: {operador}

1. Reservar turno
2. Cancelar turno (por nombre)
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
""")
    
    opcion = input("Elija una opción: ")