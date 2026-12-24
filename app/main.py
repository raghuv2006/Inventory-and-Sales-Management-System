from .cli import InventoryCLI
from .repository import ProductRepository

def main(): InventoryCLI(ProductRepository()).run()

if __name__ == '__main__': main()
