from typing import List
from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self) -> None:
        self._productos: List[Producto] = []
        self._clientes: List[Cliente] = []

    def registrar_producto(self, producto: Producto) -> bool:
        # Validación de código único
        for p in self._productos:
            if p.codigo == producto.codigo:
                return False
        self._productos.append(producto)
        return True

    def registrar_cliente(self, cliente: Cliente) -> bool:
        # Validación de identificación única
        for c in self._clientes:
            if c.identificacion == cliente.identificacion:
                return False
        self._clientes.append(cliente)
        return True

    def listar_productos(self) -> List[str]:
        # Aplica Polimorfismo llamando a mostrar_informacion() de cada objeto
        return [producto.mostrar_informacion() for producto in self._productos]

    def listar_clientes(self) -> List[str]:
        return [cliente.mostrar_informacion() for cliente in self._clientes]