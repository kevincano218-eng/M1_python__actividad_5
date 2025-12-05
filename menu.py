
subjects = []
student = []
mastudents = []
grades = []
while True:
    try:
        while True:
            selec = int(input("\n**** Bienvenido al MENÚ PRINCIPAL ****\n\n1. Gestión de Estudiantes.\n2. Gestión de Materias.\n3. Asignaciones (Estudiante ↔ Materias).\n4. Notas y Calificaciones.\n5. Reportes y Estadísticas.\n\nSelecciona una opcion: "))
            if selec < 1 or selec > 5:
                print("ERROR. Digite una opcion entre el 1 y 5.")
            else:
                print("\nIngresando...\n")
                break
        if selec == 1:
        
            while True:
                try:
                    opti1 = int(input("\n**** GESTIÓN DE ESTUDIANTE ****\n\n1. Registrar estudiante.\n2. Listar estudiantes.\n3. Consultar estudiante por ID.\n4. Eliminar estudiante.\n5. Volver al menú principal.\n\nSeleccione su opción: "))
                    if opti1 < 1 or opti1 > 5:
                        print("ERROR. Digite una opción del 1 al 5.")

                    elif opti1 == 1:
                        print("\n----REGISTRE SU ESTUDIANTE----\n")
                        name = input ("Registre el nombre del estudiante: ").lower()
                        print("\n¡Nombre registrado!\n")
                        while True:
                            try:
                                age = int(input("Registre la edad del estudiante: "))
                                if age < 1:
                                    print("\n¡ERROR! Digite valores positivos.\n")
                                else: 
                                    print("\n¡ESTUDIANTE REGISTRADO!\n")
                                    student.append({'nombre' : name, 'edad' : age})
                                    break
                            except ValueError:
                                print("\n¡ERROR! Digite un valor valido...\n")
                                

                    elif opti1 == 2:
                        if len(student) == 0:
                            print ("No hay estudiantes registrados aun.")
                            while True:
                                    try:
                                        back = int(input("\nPresione 1 para volver.\n\nDigite su opcion:  "))
                                        if back < 1 or back > 1:
                                            print ("¡ERROR! Digite 1 para volver al menú...")
                                        else:
                                            break
                                    except ValueError:
                                        print("¡ERROR! Digite 1 para volver al menú...")
                        else:
                            print ("\n----LISTA DE ESTUDIANTES----\n")
                            for est in student:
                                print(f"Estudiante: {est['nombre']} - Edad: {est['edad']}")
                            while True:
                                try:
                                    back = int(input("\nPresione 1 para volver: "))
                                    if back < 1 or back > 1:
                                        print ("¡ERROR! Digite 1 para volver al menú...")
                                    else:
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite 1 para volver al menú...")


                    elif opti1 == 3:
                        if len(student) == 0:
                            print ("\nNo hay estudiantes aun en la lista...\n")
                            while True:
                                try:
                                    back = int(input("\nPresione 1 para volver:  "))
                                    if back < 1 or back > 1:
                                        print ("¡ERROR! Digite 1 para volver al menú...")
                                    else:
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite 1 para volver al menú...")
                        else: 
                            print("\n **** CONSULTA POR ID ****\n")
                            for i, stu in enumerate(student):
                                print(f"ID {i+1} - Nombre: {stu['nombre']}")
                            while True:
                                try:
                                    number = int(input("Digite el ID del estudiante: "))
                                    if number < 0 or number > len(student):
                                        print("¡NUMERO NO VALIDO! Digite un numero dentro de la lista de estudiantes.")
                                    else:
                                        lis = student[number - 1]
                                        print(f"Esta es la info del estudiante: {lis['nombre']} - Edad: {lis['edad']}")
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite un valor valido...")
                            while True:
                                    try:
                                        back = int(input("\nPresione 1 para volver:  "))
                                        if back < 1 or back > 1:
                                            print ("¡ERROR! Digite 1 para volver al menú...")
                                        else:
                                            break
                                    except ValueError:
                                        print("¡ERROR! Digite 1 para volver al menú...")


                    elif opti1 == 4:
                        if len(student) == 0:
                            print("No hay estudiantes aun en la lista...")
                            while True:
                                    try:
                                        back = int(input("\nPresione 1 para volver:  "))
                                        if back < 1 or back > 1:
                                            print ("¡ERROR! Digite 1 para volver al menú...")
                                        else:
                                            break
                                    except ValueError:
                                        print("¡ERROR! Digite 1 para volver al menú...")
                        else:
                            print("\n **** ELIMINAR ESTUDIANTE ****\n")
                            print("Lista de estudiantes:\n")
                        
                            for i, stu in enumerate(student):
                                print(f"#{i + 1} - Nombre: {stu['nombre']} - Edad: {stu['edad']}")
                            while True:
                                try:
                                    delete = int(input("Digite el numero del estudiante que desea eliminar: "))
                                    if delete < 1 or delete > len(student):
                                        print("¡ERROR! Digita un numero que esté entre los estudiantes registrados...\n")
                                    else: 
                                        eliminate = student.pop(delete - 1)
                                        print(f"¡Estudiante {eliminate['nombre']} eliminado correctamente!")
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite un valor valido...")
                    
                    elif opti1 == 5:
                        print("Volviendo al menú principal...\n")
                        break 
                except ValueError:
                    print("¡ERROR! Digite valores válidos.")


        elif selec == 2:
            while True:
                try:
                    opti2 = int(input("\n**** GESTIÓN DE MATERIAS ****\n\n1. Registrar Nueva materia.\n2. Listar materias.\n3. Consultar materias.\n4. Eliminar materia.\n5. Volver al menú principal.\n\nSeleccione su opción: "))
                    if opti2 < 1 or opti2 > 5:
                        print("ERROR. Digite una opción del 1 al 5.")
                    elif opti2 == 1:
                        print("\n----REGISTRE SU MATERIA----\n")
                        subject = input ("Registre el nombre de la materia: ").lower()
                        print("\n¡Materia registrada!\n")
                        subjects.append({'materia' : subject})


                    elif opti2 == 2:
                        if len(subjects) == 0:
                            print ("No hay materias registradas aun.")
                            while True:
                                try:
                                    back = int(input("\nPresione 1 para volver.\n\nDigite su opcion:  "))
                                    if back < 1 or back > 1:
                                        print ("¡ERROR! Digite 1 para volver al menú...")
                                    else:
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite 1 para volver al menú...")
                        else:
                            print ("\n----LISTA DE MATERIAS----\n")
                            for i, sub in enumerate(subjects):
                                print(f"Materia #{i + 1}: {sub['materia']}")
                            while True:
                                try:
                                    back = int(input("\nPresione 1 para volver: "))
                                    if back < 1 or back > 1:
                                        print ("¡ERROR! Digite 1 para volver al menú...")
                                    else:
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite 1 para volver al menú...")


                    elif opti2 == 3:
                        if len(subjects) == 0:
                            print ("No hay materias registradas aun.")
                            while True:
                                try:
                                    back = int(input("\nPresione 1 para volver.\n\nDigite su opcion:  "))
                                    if back < 1 or back > 1:
                                        print ("¡ERROR! Digite 1 para volver al menú...")
                                    else:
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite 1 para volver al menú...")
                        else:
                            print("\n **** CONSULTA POR ID ****\n")
                            for i, subjc in enumerate(subjects):
                                print(f"ID de materia #{i+1} = {i + 1}.")
                            while True:
                                try:
                                    number2 = int(input("Digite el ID de la materia: "))
                                    if number2 < 0 or number2 > len(subjects):
                                        print("¡NUMERO NO VALIDO! Digite un numero dentro de la lista de estudiantes.")
                                    else:
                                        lis = subjects[number2 - 1]
                                        print(f"Esta es la info de la materia: {lis['materia']}")
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite un valor valido...")
                            while True:
                                    try:
                                        back = int(input("\nPresione 1 para volver:  "))
                                        if back < 1 or back > 1:
                                            print ("¡ERROR! Digite 1 para volver al menú...")
                                        else:
                                            break
                                    except ValueError:
                                        print("¡ERROR! Digite 1 para volver al menú...")


                    elif opti2 == 4:
                        if len(subjects) == 0:
                            print("No hay materias aun en la lista...")
                            while True:
                                try:
                                    back = int(input("\nPresione 1 para volver:  "))
                                    if back < 1 or back > 1:
                                        print ("¡ERROR! Digite 1 para volver al menú...")
                                    else:
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite 1 para volver al menú...")
                        else:
                            print("\n **** ELIMINAR MATERIA ****\n")
                            print("Lista de materias:\n")

                            for i, subje in enumerate(subjects):
                                print(f"#{i + 1} - Nombre: {subje['materia']}.")
                            while True:
                                try:
                                    delete = int(input("\nDigite el numero de la materia que desea eliminar: "))
                                    if delete < 1 or delete > len(subjects):
                                        print("¡ERROR! Digita un numero que esté entre las materias registradas...\n")
                                    else: 
                                        eliminate = subjects.pop(delete - 1)
                                        print(f"Materia {eliminate['materia']} eliminada correctamente!")
                                        break
                                except ValueError:
                                    print("¡ERROR! Digite un valor valido...")


                    elif opti2 == 5:
                        print("Volviendo al menú principal...\n")
                        break 
                except ValueError:
                    print("¡ERROR! Digite valores válidos.")



        elif selec == 3:
            while True:
                try:
                    opti3 = int(input("\n--- ASIGNACIONES (Estudiante ↔ Materias) ----\n\n1. Asignar materia a estudiante.\n2. Ver materias de un estudiante.\n3. Ver estudiantes por materia.\n4. Quitar materia a un estudiante.\n5. Volver al menú principal.\n\nSeleccione su opción: "))
                    if opti3 < 1 or opti3 > 5:
                        print("ERROR. Digite una opción del 1 al 5.")

                    elif opti3 == 1:
                            print("\n **** ASIGNACIÓN DE MATERIAS ****\n")
                            if len(student) == 0:
                                print("No hay estudiantes registrados.")
                                continue
                            if len(subjects) == 0:
                                print("No hay materias registradas.")
                                continue
                            print("---- Estudiantes ----")
                            for i, stu in enumerate(student):
                                print(f"{i+1}. {stu['nombre']}")
                            while True:
                                try:
                                    est_id = int(input("Seleccione el ID del estudiante: "))
                                    if est_id < 1 or est_id > len(student):
                                        print ("¡ERROR! Digita el ID de un estudiante dentro del rango valido")
                                    else:
                                        estudiante = student[est_id - 1]
                                        break
                                except ValueError:
                                    print("Ingrese un número válido.")
                            print("\n---- Materias ----")
                            for i, mat in enumerate(subjects):
                                print(f"{i+1}. {mat['materia']}")
                            while True:
                                try:
                                    sub_id = int(input("Seleccione el ID de la materia: "))
                                    if sub_id < 1 or sub_id > len(subjects):
                                        print ("¡ERROR! Digita el ID de un estudiante dentro del rango valido")
                                    else:
                                        materias = subjects[sub_id - 1]["materia"]
                                        break
                                except ValueError:
                                    print("Ingrese un número válido.")
                            
                            existe = None
                            for relacion in mastudents:
                                if relacion["estudiante"] == estudiante:
                                    existe = relacion
                                    break
                            if existe is None:
                                mastudents.append({
                                    "estudiante": estudiante,
                                    "materias":  [materias]
                                    })
                                print(f"Materia '{materias}' asignada al estudiante '{estudiante['nombre']}'.")
                            else:
                                if materias not in existe["materias"]:
                                    existe['materias'].append(materias)
                                    int(f"Materia '{materias}' asignada al estudiante '{estudiante['nombre']}'.")
                                else:
                                    print("La materia ya está asignada a este estudiante.")


                    elif opti3 == 2:
                    
                        print("\n**** VER MATERIAS DE UN ESTUDIANTE ****\n")
                        if len(student) == 0:
                            print("No hay estudiantes registrados.")
                            continue
                        if len(mastudents) == 0:
                            print("No hay asignaciones registradas aún.")
                            continue
                        print("---- Estudiantes ----")
                        for i, stu in enumerate(student):
                            print(f"{i+1}. {stu['nombre']}")
                        while True:
                            try:
                                est_id = int(input("Seleccione el ID del estudiante: "))
                                if est_id < 1 or est_id > len(student):
                                    print("¡ERROR! Digite un ID válido.")
                                else:
                                    estudiante = student[est_id - 1]
                                    break
                            except ValueError:
                                print("Ingrese un número válido.")
                        
                        asignacion = None
                        for relacion in mastudents:
                            if relacion["estudiante"] == estudiante:
                                asignacion = relacion
                                break
                        if asignacion is None:
                            print(f"\nEl estudiante '{estudiante['nombre']}' NO tiene materias asignadas.")
                        else:
                            print(f"\nMaterias asignadas a '{estudiante['nombre']}':\n")
                            for mat in asignacion["materias"]:
                                print(f"- {mat}")
                        input("\nPresione ENTER para continuar...")


                    elif opti3 == 3:
                        print("\n**** VER ESTUDIANTES POR MATERIA ****\n")
                        if len(subjects) == 0:
                            print("No hay materias registradas.")
                            continue
                        if len(mastudents) == 0:
                            print("No hay asignaciones registradas aún.")
                            continue
                        print("---- MATERIAS ----")
                        for i, sub in enumerate(subjects):
                            print(f"{i+1}. {sub['materia']}")
                        while True:
                            try:
                                sub_id = int(input("Seleccione el ID de la materia: "))
                                if sub_id < 1 or sub_id > len(subjects):
                                    print("¡ERROR! Digite un ID válido.")
                                else:
                                    materia = subjects[sub_id - 1]["materia"]
                                    break
                            except ValueError:
                                print("Ingrese un número válido.")
                        print(f"\nEstudiantes que cursan '{materia}':\n")

                        encontrados = False
                        for relacion in mastudents:
                            if materia in relacion["materias"]:
                                est = relacion["estudiante"]
                                print(f"- {est['nombre']} (edad: {est['edad']})")
                                encontrados = True
                        if not encontrados:
                            print(f"No hay estudiantes inscritos en la materia '{materia}'.")
                        input("\nPresione ENTER para continuar...")


                    elif opti3 == 4:
                        print("\n**** QUITAR MATERIA A UN ESTUDIANTE ****\n")
                        if len(student) == 0:
                            print("No hay estudiantes registrados.")
                            continue
                        if len(mastudents) == 0:
                            print("No hay asignaciones registradas aún.")
                            continue
                        print("---- ESTUDIANTES ----")
                        for i, stu in enumerate(student):
                            print(f"{i+1}. {stu['nombre']}")
                        while True:
                            try:
                                est_id = int(input("Seleccione el ID del estudiante: "))
                                if est_id < 1 or est_id > len(student):
                                    print("¡ERROR! Digite un ID válido.")
                                else:
                                    estudiante = student[est_id - 1]
                                    break
                            except ValueError:
                                print("Ingrese un número válido.")

                        asignacion = None
                        for relacion in mastudents:
                            if relacion["estudiante"] == estudiante:
                                asignacion = relacion
                                break

                        if asignacion is None or len(asignacion["materias"]) == 0:
                            print(f"\nEl estudiante '{estudiante['nombre']}' NO tiene materias asignadas.")
                            input("\nPresione ENTER para continuar...")
                            continue

                        print(f"\nMaterias asignadas a {estudiante['nombre']}:\n")
                        for i, mat in enumerate(asignacion["materias"]):
                            print(f"{i+1}. {mat}")
                        while True:
                            try:
                                mat_id = int(input("\nSeleccione el ID de la materia a quitar: "))
                                if mat_id < 1 or mat_id > len(asignacion["materias"]):
                                    print("¡ERROR! Digite un ID válido.")
                                else:
                                    materia_quitar = asignacion["materias"].pop(mat_id - 1)
                                    print(f"\nMateria '{materia_quitar}' retirada correctamente.")
                                    break
                            except ValueError:
                                print("Ingrese un número válido.")
                        if len(asignacion["materias"]) == 0:
                            mastudents.remove(asignacion)
                        input("\nPresione ENTER para continuar...")


                    elif opti3 == 5:
                        print("Volviendo al menú principal...")
                        break
                except ValueError:
                    print("¡ERROR! Digite valores válidos.")


        elif selec == 4:
            while True:
                try:
                    opti4 = int(input("\n---- MENÚ DE NOTAS Y CALIFICACIONES ----\n\n1. Registrar nota para un estudiante.\2. Ver notas por materia\n3. Ver promedio de un estudiante\n4. Eliminar una nota\n5. Volver al menú principal\n\nSeleccione una opción: "))
                    if opti4 < 1 or opti4 > 5:
                        print("ERROR. Digite una opción entre 1 y 5.")


                    elif opti4 == 1:
                        if len(student) == 0 or len(subjects) == 0:
                            print("Debe tener estudiantes y materias registradas.")
                            continue

                        print("\n--- Estudiantes ---")
                        for i, stu in enumerate(student):
                            print(f"{i+1}. {stu['nombre']}")
                        est_id = int(input("Seleccione estudiante: "))
                        est = student[est_id - 1]

                        print("\n--- Materias ---")
                        for i, sub in enumerate(subjects):
                            print(f"{i+1}. {sub['materia']}")
                        sub_id = int(input("Seleccione materia: "))
                        materia = subjects[sub_id - 1]["materia"]

                        while True:
                            try:
                                nota = float(input("Digite la nota (0.0 a 5.0): "))
                                if nota < 0 or nota > 5:
                                    print("Nota inválida.")
                                else:
                                    break
                            except ValueError:
                                print("Digite un número válido.")

                        grades.append({
                            "estudiante": est,
                            "materia": materia,
                            "nota": nota
                        })
                        print("\n¡Nota registrada exitosamente!")

                    elif opti4 == 2:
                        if len(grades) == 0:
                            print("No hay notas registradas.")
                            continue

                        print("\n--- Materias ---")
                        for i, sub in enumerate(subjects):
                            print(f"{i+1}. {sub['materia']}")
                        sub_id = int(input("Seleccione materia: "))
                        materia = subjects[sub_id - 1]["materia"]

                        print(f"\nNotas registradas para {materia}:\n")
                        encontrado = False
                        for g in grades:
                            if g["materia"] == materia:
                                print(f"{g['estudiante']['nombre']}: {g['nota']}")
                                encontrado = True

                        if not encontrado:
                            print("No hay notas para esta materia.")


                    elif opti4 == 3:
                        if len(grades) == 0:
                            print("No hay notas registradas.")
                            continue

                        print("\n--- Estudiantes ---")
                        for i, stu in enumerate(student):
                            print(f"{i+1}. {stu['nombre']}")
                        est_id = int(input("Seleccione estudiante: "))
                        est = student[est_id - 1]

                        notas = [g["nota"] for g in grades if g["estudiante"] == est]

                        if len(notas) == 0:
                            print("El estudiante no tiene notas.")
                        else:
                            prom = sum(notas) / len(notas)
                            print(f"Promedio de {est['nombre']}: {prom:.2f}")


                    elif opti4 == 4:
                        if len(grades) == 0:
                            print("No hay notas registradas.")
                            continue

                        print("\n--- Notas registradas ---")
                        for i, g in enumerate(grades):
                            print(f"{i+1}. {g['estudiante']['nombre']} - {g['materia']} : {g['nota']}")

                        delete = int(input("Seleccione la nota a eliminar: "))
                        eliminado = grades.pop(delete - 1)
                        print(f"Nota eliminada ({eliminado['estudiante']['nombre']} - {eliminado['materia']})")

                    elif opti4 == 5:
                        print("Volviendo al menú principal...")
                        break

                except ValueError:
                    print("¡ERROR! Digite valores válidos.")

        elif selec == 5:
            while True:
                try:
                    opti5 = int(input("\n---- MENÚ DE REPORTES Y ESTADÍSTICAS ----\n\n1. Promedios detallados por estudiante\n2. Estudiante con mejor promedio\n3. Porcentaje de aprobación del grupo\n4. Promedio general del grupo\n5. Ranking de estudiantes\n6. Volver al menú principal\n\nSeleccione una opción: "))
                    if opti5 < 1 or opti5 > 6:
                        print("ERROR. Digite entre 1 y 6.")

                    elif opti5 == 1:
                        if len(grades) == 0:
                            print("No hay notas registradas.")
                            continue

                        print("\n--- Promedios por estudiante ---\n")
                        for est in student:
                            notas = [g["nota"] for g in grades if g["estudiante"] == est]
                            if len(notas) > 0:
                                prom = sum(notas) / len(notas)
                                print(f"{est['nombre']}: {prom:.2f}")
                            else:
                                print(f"{est['nombre']}: sin notas")


                    elif opti5 == 2:
                        mejor = None
                        mejor_prom = -1

                        for est in student:
                            notas = [g["nota"] for g in grades if g["estudiante"] == est]
                            if len(notas) > 0:
                                prom = sum(notas) / len(notas)
                                if prom > mejor_prom:
                                    mejor_prom = prom
                                    mejor = est

                        if mejor:
                            print(f"\nMejor estudiante: {mejor['nombre']} con promedio {mejor_prom:.2f}")
                        else:
                            print("No hay notas registradas.")


                    elif opti5 == 3:
                        if len(grades) == 0:
                            print("No hay notas registradas.")
                            continue

                        aprobadas = len([g for g in grades if g["nota"] >= 3])
                        porcentaje = (aprobadas / len(grades)) * 100
                        print(f"\nPorcentaje de aprobación del grupo: {porcentaje:.2f}%")


                    elif opti5 == 4:
                        if len(grades) == 0:
                            print("No hay notas registradas.")
                            continue

                        prom_general = sum([g["nota"] for g in grades]) / len(grades)
                        print(f"\nPromedio general del grupo: {prom_general:.2f}")


                    elif opti5 == 5:
                        ranking = []

                        for est in student:
                            notas = [g["nota"] for g in grades if g["estudiante"] == est]
                            if len(notas) > 0:
                                prom = sum(notas) / len(notas)
                                ranking.append((est["nombre"], prom))

                        ranking.sort(key=lambda x: x[1], reverse=True)

                        print("\n--- Ranking de estudiantes ---\n")
                        for i, (nombre, prom) in enumerate(ranking, start=1):
                            print(f"{i}. {nombre} - Promedio: {prom:.2f}")

                    elif opti5 == 6:
                        print("Volviendo al menú principal...\n")
                        break
                except ValueError:
                    print("¡ERROR! Digite valores válidos.")
    except ValueError:
        print("¡ERROR! Digite una opción válida.")