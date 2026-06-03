print("-"*90)
print("\n Bienvenido al registro de calificion \n")
print("-"*90)

asignatura = ["Matemática", "Fundamentos de Programación", "DevOps", "Inteligencia Artificial",
"Ciencia de Datos"]

informacion = {
    "nombre":[],
    "promedio":0.0,
    
}
notas = []

while True:
    print("")
    while True:
        nombre = input("ingresa el nombre del estudiante: ").lower()
        if len(nombre) >= 6 and not nombre.isdigit():
            informacion["nombre"] = nombre
            break
        else:
            print("tu nombre debe ser mayor a 6 y no debe contener numeros")

    for asig in asignatura:
        while True:
            try:
                materia = float(input(f"ingresa la nota de la asignatura {asig}: "))
                if 1.0 <= materia <= 7.0:
                    print(f"nota de {asig} registrado correctamente ")
                    notas.append(materia)
                    break
                else:
                    print(" ¡ERROR1, la nota debe ser mayor o igual a 1")
            except ValueError:
                print("ingresa un valor valido")


    promedio = sum(notas)/ len(notas)
    informacion["promedio"] = promedio

    print("="*90)
    print("\n RESUMEN")
    for clave, valor in informacion.items():
        print("-"*90)
        print(f"{clave:>}: {valor} ")
        print("-"*90)

    print("")
    pregunta = input("quieres registrar otro calificacion (si/no): ")
    if pregunta != "si":
        print("gracias por utilizar nuestro software")
        print("cerrando sistema")
        print("="*90)
        break
    

