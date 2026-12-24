def validate_name(value: str) -> str:
    value = value.strip()
    if not value: raise ValueError('El nombre no puede estar vacío.')
    if len(value) > 120: raise ValueError('El nombre no puede superar 120 caracteres.')
    return value

def validate_category(value: str) -> str:
    value = value.strip()
    if not value: raise ValueError('La categoría no puede estar vacía.')
    if len(value) > 80: raise ValueError('La categoría no puede superar 80 caracteres.')
    return value

def validate_price(value: str) -> float:
    try: price = float(value)
    except ValueError as exc: raise ValueError('El precio debe ser numérico.') from exc
    if price < 0: raise ValueError('El precio no puede ser negativo.')
    return round(price, 2)

def validate_stock(value: str) -> int:
    try: stock = int(value)
    except ValueError as exc: raise ValueError('El stock debe ser un número entero.') from exc
    if stock < 0: raise ValueError('El stock no puede ser negativo.')
    return stock
