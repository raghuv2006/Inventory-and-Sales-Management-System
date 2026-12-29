from decimal import Decimal, InvalidOperation


def validate_name(value):
    name = value.strip()
    if not name or len(name) > 120:
        raise ValueError("Use a product name of 1 to 120 characters.")
    return name


def validate_category(value):
    category = value.strip()
    if not category or len(category) > 80:
        raise ValueError("Use a category of 1 to 80 characters.")
    return category


def validate_price(value):
    # Match the DECIMAL(10, 2) column without floating-point rounding.
    try:
        price = Decimal(value.strip())
    except InvalidOperation:
        raise ValueError("Enter a number for the price.")
    if not price.is_finite() or price < 0 or price > Decimal("99999999.99"):
        raise ValueError("Price must be between 0 and 99999999.99.")
    if price != round(price, 2):
        raise ValueError("Enter at most two decimal places.")
    return round(price, 2)


def validate_stock(value):
    try:
        stock = int(value)
    except ValueError:
        raise ValueError("Stock must be a whole number.")
    if stock < 0 or stock > 2147483647:
        raise ValueError("Stock must be between 0 and 2147483647.")
    return stock


def validate_quantity(quantity):
    if type(quantity) is not int or not 1 <= quantity <= 2147483647:
        raise ValueError("Quantity must be a positive whole number up to 2147483647.")
    return quantity
