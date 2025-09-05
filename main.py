from Cliente import Cliente
from Libro import Libro
from Pedido import Pedido

estado = True
clientes = {}
productos = {}
pedido = Pedido()

#Menú principal
while estado:
    try:
        print("\n--- Menú Principal ---")
        print("1. Registrar un nuevo cliente")
        print("2. Registrar producto")
        print("3. Actualizar Stock")
        print("4. Crear un pedido")
        print("5. Salir")
        opcion = int(input("Ingrese una opción: "))

    #Opción de registrar un nuevo cliente
        if opcion == 1:
            try:    
                rut = input("Ingrese el rut: ")
                nombre = input("Ingrese el nombre: ")
                correo = input("Ingrese el correo: ")
                telefono = input("Ingrese el telefono: ")
                nuevoCliente = Cliente(rut, nombre, correo, telefono)
                clientes[nuevoCliente.getRut()] = {"nombre": nuevoCliente.getNombre()}
                print(clientes)
            except ValueError:
                print("Error durante el registro de cliente")

    #Opción de registrar un nuevo producto
        elif opcion == 2:
            codigo = int(input("Ingrese el código del producto: "))
            autor = input("Ingrese el nombre del autor: ").lower()
            titulo = input("Ingrese el titulo: ").lower()
            precio = int(input("Ingrese el valor del producto: "))
            stock = int(input("Ingrese el stock del producto: "))
            producto = Libro(codigo, autor, titulo, precio, stock)
            productos[producto.getCodigo()] = {"autor": producto.getAutor(),"titulo": producto.getTitulo(), "precio": producto.getPrecio(), "stock": producto.getStock()}
            print(f"Producto con el código {producto.getCodigo()} agregado correctamente")

    #Opción para actualizar el Stock
        elif opcion == 3:
            print(f"Productos en tienda:\n {productos.items()}")
            codigo = int(input("Ingrese el código del producto al que desea cambiarle el stock: "))
            nuevoStock = int(input("Ingrese el nuevo stock: "))
            if codigo in productos:
                productos[codigo]["stock"] = nuevoStock
                print(f"Nuevo Stock {productos[codigo]["stock"]}")
                print("Producto actualizado")
            else:
                raise ValueError()
    #Opción de crear un pedido
        elif opcion == 4:
            submenu = True
            #Validación de usuario
            rut = input("Ingrese el rut del cliente: ") 
            if rut in clientes:
            
            #Submenú de opciones de usuario (Sesión iniciada)   
                while submenu: 
                        print(f"----------- Hola {clientes[rut]["nombre"]} -----------")
                        print("1. Agregar producto")
                        print("2. Eliminar producto")
                        print("3. Ver Pedido/Pagar")
                        print("4. Ver Tienda")
                        print("5. Atrás")
                        subopcion = int(input("Ingrese la opción que desea: "))
                
                #Opcion para agregar un producto al pedido
                        if subopcion == 1:
                            print(f"Productos en tienda:\n {productos.items()} \n")
                            codigo = int(input("Ingrese el código del producto que desea agregar: "))
                            if codigo in productos:
                                cantidad = int(input("Ingrese la cantidad: "))
                            #Comprobar disponibilidad de stock
                                if productos[codigo]["stock"] < cantidad:
                                    raise ValueError(f"Lo siento, sólo quedan {productos[codigo]["stock"]} unidades")
                            #Descuenta el stock de inventario
                                productos[codigo]["stock"] -= cantidad
                                autor = productos[codigo]["autor"]
                                titulo = productos[codigo]["titulo"]
                                precio = productos[codigo]["precio"]
                            #Agrega el nuevo producto al pedido
                                pedido.agregarPedido(codigo, autor, titulo, precio, cantidad)
                                print(pedido.pedido)
                                print("Articulo agregado exitosamente al pedido")
                            else:
                                print("Código incorrecto, intente nuevamente")
                
                #Opción para eliminar un producto del pedido
                        elif subopcion == 2:
                            print(f"Este es su pedido actual: {pedido.pedido}")
                            codigo = int((input("Ingrese el codigo del producto que desea eliminar: ")))
                            if codigo in pedido.pedido:
                                cantidad = int(input("Ingrese la cantidad: "))
                                pedido.eliminarProducto(codigo, cantidad)
                            else:
                                raise ValueError("Codigo no encontrado")
                
                #Opción para ver el pedido actual y el total de la compra
                        elif subopcion == 3:
                            print(f"Este es su pedido actual: {pedido.pedido}")
                            resultado = 0
                            for codigo, descripcion in pedido.pedido.items():
                                resultado += pedido.calcularTotalCompra(codigo, descripcion["cantidad"])
                            print(f"El total de su compra es de ${resultado} pesos")
                
                #Opción para ver los productos en la tienda
                        elif subopcion == 4:
                            print(f"Productos en tienda:\n {productos.items()} \n")
                
                #Opción para salir
                        elif subopcion == 5:
                            print("Cerrando sesión...")
                            submenu = False

    #Opción para finalizar el programa
        elif opcion == 5:
            print("Saliendo del sistema, hasta pronto!")
            estado = False
    except ValueError:  
        print("Error")

