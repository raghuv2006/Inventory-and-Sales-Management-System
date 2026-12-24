from .models import Product
from .repository import ProductRepository
from .validators import validate_name, validate_category, validate_price, validate_stock

class InventoryCLI:
    def __init__(self, repository: ProductRepository): self.repository = repository
    def run(self):
        while True:
            self.show_menu(); option=input('Seleccione una opción: ').strip()
            try:
                if option=='1': self.list_products()
                elif option=='2': self.search_products()
                elif option=='3': self.create_product()
                elif option=='4': self.update_product()
                elif option=='5': self.delete_product()
                elif option=='6': self.show_inventory_value()
                elif option=='0': print('\nHasta luego.'); return
                else: print('\nOpción no válida.')
            except Exception as exc: print(f'\nNo fue posible completar la operación: {exc}')
    @staticmethod
    def show_menu():
        print('\n'+'='*40); print(' INVENTORY MANAGEMENT SYSTEM'); print('='*40)
        print('1. Listar productos'); print('2. Buscar productos'); print('3. Crear producto'); print('4. Actualizar producto'); print('5. Eliminar producto'); print('6. Valor total del inventario'); print('0. Salir'); print('='*40)
    def list_products(self): self.print_products(self.repository.list_all())
    def search_products(self): self.print_products(self.repository.search(input('Nombre a buscar: ')))
    def create_product(self):
        p=self.read_product_data(); print(f'\nProducto creado con ID {self.repository.create(p)}.')
    def update_product(self):
        pid=int(input('ID del producto: ')); p=Product(pid, validate_name(input('Nuevo nombre: ')), validate_category(input('Nueva categoría: ')), validate_price(input('Nuevo precio: ')), validate_stock(input('Nuevo stock: '))); self.repository.update(p); print('\nProducto actualizado.')
    def delete_product(self):
        pid=int(input('ID del producto a eliminar: '))
        if input('Escriba SI para confirmar: ').strip().upper()=='SI': self.repository.delete(pid); print('\nProducto eliminado.')
        else: print('\nOperación cancelada.')
    def show_inventory_value(self): print(f'\nValor total del inventario: ${self.repository.total_inventory_value():,.2f}')
    @staticmethod
    def read_product_data():
        return Product(None, validate_name(input('Nombre: ')), validate_category(input('Categoría: ')), validate_price(input('Precio: ')), validate_stock(input('Stock: ')))
    @staticmethod
    def print_products(products):
        if not products: print('\nNo se encontraron productos.'); return
        print('\n'+'-'*90); print(f"{'ID':<5}{'NOMBRE':<28}{'CATEGORÍA':<20}{'PRECIO':>15}{'STOCK':>10}"); print('-'*90)
        for p in products: print(f'{p.id:<5}{p.name[:26]:<28}{p.category[:18]:<20}${p.price:>13,.2f}{p.stock:>10}')
        print('-'*90)
