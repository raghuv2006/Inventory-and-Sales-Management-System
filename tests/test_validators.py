import pytest
from app.validators import validate_name, validate_category, validate_price, validate_stock

def test_name_strip(): assert validate_name('  Teclado  ') == 'Teclado'
def test_empty_name():
    with pytest.raises(ValueError): validate_name(' ')
def test_zero_price(): assert validate_price('0') == 0.0
def test_negative_price():
    with pytest.raises(ValueError): validate_price('-1')
def test_stock(): assert validate_stock('15') == 15
def test_negative_stock():
    with pytest.raises(ValueError): validate_stock('-3')
def test_empty_category():
    with pytest.raises(ValueError): validate_category('')
