#proyecto final
#sistema de control de acceso y ventas para un boliche
nombre_boliche="eclipse"
clave = "boliche123"
print(f"===BIENVENIDO A {nombre_boliche.upper()}===")
ingrese_usuario =input("ingrese usuario:")
ingreso = input("ingrese contraseña:")
while ingreso != clave:
  print("contraseña incorrecta")
  ingreso = input("ingrese la contraseña nuevamente:")
print("acceso permitido")
#variables del sistema 
clientes = []
total_entradas = 0
total_recaudado = 0
PRECIO_ENTRADA = 30
# MENU PRINCIPAL
while True:
    print("\n=====SISTEMA DE CONTROL DE BOLICHES =====")
    print("1. Registrar entrada")
    print("2. Agregar entradas")
    print("3. Ver informacion")
    print("4. Salir")
    opcion = input("seleccione una opcion :").strip()
    if opcion == "1":
       print("\n---REGISTRAR ENTRADA---")
       nombre =input("nombre: ")
       edad = int(input("edad: "))
       if edad <18:
          print("❌ Menor de edad. No puede ingresar")
       else:
           clientes.append(nombre)
           total_entradas += 1
           total_recaudado +=PRECIO_ENTRADA
           print (f"✅ {nombre} registrado. Entrada: ${PRECIO_ENTRADA}") 
    elif opcion == "2":
        print("\n--- AGREGAR ENTRADAS--- ")
        cantidad =int(input("¿cuantas entradas desea agregar?: "))
        if cantidad > 0:
            total_entradas += cantidad *PRECIO_ENTRADA 
            total_recaudado += cantidad * PRECIO_ENTRADA
            print(f"✅ se agregaron {cantidad}entrdas.Total ${cantidad* PRECIO_ENTRADA}")
        else:
            print ("❌ cantidad invalida")
    elif opcion == "3":
            print("\n---VER INFORMACION---")
            print(f"boliche:{nombre_boliche}")
            print(f"Total de entradas vendidas: {total_entradas}")
            print (f"Total recaudado: $ {total_recaudado}")
            print("lista de clientes Registrados {len(clientes)}:")
            print("lista de clientes")
            if len(clientes) ==0:
              print("no hay clientes registrados")               
            else:
                for i, cliente in enumerate(clientes,1):
                    print(f"{i}. {cliente}")
    elif opcion == "4":
            print("cerrando sistema...")
            break
    else:
            print("❌ opcio  incorrecta")   
       
     
