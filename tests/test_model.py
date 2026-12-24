from app.models import Product

def test_product_model():
    p=Product(None,'Mouse','Periféricos',95000.0,20)
    assert p.name=='Mouse' and p.stock==20
