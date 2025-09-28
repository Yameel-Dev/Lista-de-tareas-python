import os
if os.path.exists("tareas.txt"):
    with open("tareas.txt", "r", encoding="utf-8") as f:
        tareas = [line.strip() for line in f.readlines()]

tareas = []

while True:
    print("\n--- Gestor de Tareas ---")
    print("1.Agregar tareas")
    print("2.Ver tareas")
    print("3.Completar tareas")
    print("4.Eliminar tareas")
    print("5.Salir")

    opcion=int(input("Elige una opcion"))
    
    
    
    if opcion==1:
        nueva_tarea = input("Escribe una nueva tarea")
        tareas.append(nueva_tarea)
        print("👍 Tarea agregada.")

    elif opcion==2:
        if not tareas:
            print("❌No hay tareas")

        else:
         print("📃Lista de tareas")
         for i, tarea in enumerate(tareas, start=1):
          print(f"{i}. {tarea}")


    elif opcion==3:
        indice = int (input("Numero de tareas a completar"))
        if 0 < indice <= len(tareas):
         if "👍" not in tareas [indice-1]:
            tareas[indice-1] = tareas[indice-1]+"👍"
            print(f"👍Tarea completada:{tareas [indice-1]}")
         else: print("Esta tarea ya estaba completada")
        else:
            print("⚠️Numero invalido")

    elif opcion ==4:
        indice= int (input("Numero de tarea a elminar"))
        if 0 < indice <= len(tareas):
            eliminada = tareas.pop(indice-1)
            print(f"🗑️Tarea eliminada:{eliminada}")

        else:
            (print ("⚠️Numero invalido"))

    elif opcion == 5:
       print("Hasta luego")
       break
    else:
        print("Opcion invalida. Intenta nuevamente")


        



        