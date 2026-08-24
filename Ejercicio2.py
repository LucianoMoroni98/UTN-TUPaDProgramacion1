
usuario_correcto = "alumno"
clave_correcta = "python123"
acceso = False

for x in range (3):
    print(f"Intento {x+1}/3")
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if (usuario != usuario_correcto) or (clave != clave_correcta):
        print("Error: credenciales inválidas")
    else:
        acceso = True
        print("Acceso concedido")
        break

if acceso == False:
    print("Cuenta bloqueada")
else:
    print("""1. Ver estado de inscripción 
2. Cambiar clave 
3. Mostrar mensaje motivacional 
4. Salir""")
    opcion = (input("Eliga una opción: "))

    while opcion != "4":
        if not (opcion.isdigit()):
            print("Ingrese una opcion valida 1-2-3-4")
        elif opcion == "1":
            print("Estado de inscripcion: Inscripto")
        elif opcion == "2":
            cambio_clave = False
            while (cambio_clave == False):
                nueva_clave = input("Nueva clave (minimo 6 caracteres): ")
                if len(nueva_clave) < 6:
                    print("Error: la clave debe tener al menos 6 caracteres.")
                else:
                    clave_confirmada = input("Confirme su clave: ")
                    if nueva_clave == clave_confirmada:
                        clave_correcta = nueva_clave
                        print("Clave cambiada")
                        cambio_clave = True
                    else:
                        print("Las claves no coinciden")
        elif opcion == "3":
            print("Cree en ti mismo. No en el mí que cree en ti. Ni en el tú que cree en mi. ¡Cree en el tú... que cree en ti mismo!")
        else:
            print("Ingrese un una opción válida (1-2-3-4)")
        
        print("""
1. Ver estado de inscripción 
2. Cambiar clave 
3. Mostrar mensaje motivacional 
4. Salir
""")
        opcion = (input("Eliga una opción: "))
