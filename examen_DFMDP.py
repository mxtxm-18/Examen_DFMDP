# Examen final 2u 
# DFMDP

import mysql.connector
conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456789",
    database="restaurante_db"
)
cursor = conexion.cursor()
print("BIENVENIDO AL SISTEMA DEL RESTAURANTE\n")
while True:
    print("Seleccione una opción:")
    print("1. Agregar un plato")
    print("2. Eliminar un plato")
    print("3. Mostrar el menu actual")
    print("4. Salir")
    opcion = input("Ingrese el número de la opción deseada: ")
    if opcion == "1":
        plato = input("Ingrese el nombre del platillo a agregar: ").strip()
        if plato:
            sql = "INSERT INTO platos (nombre) VALUES (%s)"
            valores = (plato,)
            cursor.execute(sql, valores)
            conexion.commit()
            print(f"Plato '{plato}' agregado correctamente al menu.\n")
        else:
            print("no se puede agregar el platillo.\n")
    elif opcion == "2":
        plato = input("Ingrese el nombre del platillo a eliminar: ").strip()
        sql = "DELETE FROM platos WHERE nombre = %s"
        valores = (plato,)
        cursor.execute(sql, valores)
        conexion.commit()
        if cursor.rowcount > 0:
            print(f"Plato '{plato}' eliminado del menu.\n")
        else:
            print(f"El plato '{plato}' no se encuentra en el menu.\n")

    elif opcion == "3":
        cursor.execute("SELECT id, nombre FROM platos")
        platos = cursor.fetchall()
        if len(platos) == 0:
            print("El menu esta vacio. No hay platos registrados.\n")
        else:
            print("\nMENU ACTUAL DEL RESTAURANTE")
            for plato in platos:
                print(f"{plato[0]}. {plato[1]}")
            print()

    elif opcion == "4":
        print("GRACIAS POR USAR EL SISTEMA DEL RESTAURANTE")
        break
    else:
        print("Opcion no valida. Ingrese una de las disponibles\n")
cursor.close()
conexion.close()