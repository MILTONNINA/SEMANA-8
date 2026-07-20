from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def menu_principal() -> None:
    restaurante = Restaurante()

    while True:
        print("\n========================================")
        print("===      SISTEMA DE RESTAURANTE      ===")
        print("========================================")
        print("1. Registrar producto")
        print("2. Registrar bebida")
        print("3. Registrar cliente")
        print("4. Listar productos")
        print("5. Listar clientes")
        print("6. Salir")
        print("========================================")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- Registro de Producto ---")
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                precio = float(input("Precio: ").strip())
                nuevo_producto = Producto(codigo, nombre, categoria, precio)
                if restaurante.registrar_producto(nuevo_producto):
                    print("✅ Producto registrado exitosamente.")
                else:
                    print("❌ Error: Ya existe un producto registrado con ese código.")
            except ValueError:
                print("❌ Error: Ingrese un precio numérico válido.")

        elif opcion == "2":
            print("\n--- Registro de Bebida ---")
            codigo = input("Código: ").strip()
            nombre = input("Nombre: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                precio = float(input("Precio: ").strip())
                tamano = input("Tamaño (ej. 500ml, 1L): ").strip()
                tipo_envase = input("Tipo de envase (ej. Botella, Lata): ").strip()
                nueva_bebida = Bebida(codigo, nombre, categoria, precio, tamano, tipo_envase)
                if restaurante.registrar_producto(nueva_bebida):
                    print("✅ Bebida registrada exitosamente.")
                else:
                    print("❌ Error: Ya existe un producto con ese código.")
            except ValueError:
                print("❌ Error: Ingrese un precio numérico válido.")

        elif opcion == "3":
            print("\n--- Registro de Cliente ---")
            identificacion = input("Identificación / Cédula: ").strip()
            nombre = input("Nombre completo: ").strip()
            correo = input("Correo electrónico: ").strip()
            nuevo_cliente = Cliente(identificacion, nombre, correo)
            if restaurante.registrar_cliente(nuevo_cliente):
                print("✅ Cliente registrado exitosamente.")
            else:
                print("❌ Error: Ya existe un cliente con esa identificación.")

        elif opcion == "4":
            print("\n--- Listado de Productos y Bebidas ---")
            productos = restaurante.listar_productos()
            if not productos:
                print("No hay productos registrados.")
            else:
                for info in productos:
                    print(info)

        elif opcion == "5":
            print("\n--- Listado de Clientes ---")
            clientes = restaurante.listar_clientes()
            if not clientes:
                print("No hay clientes registrados.")
            else:
                for info in clientes:
                    print(info)

        elif opcion == "6":
            print("Saliendo del sistema...")
            break
        else:
            print("❌ Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    menu_principal()