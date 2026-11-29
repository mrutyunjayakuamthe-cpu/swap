from product import get_product_info

def test_get_product_info():
    result = get_product_info(101, "laptop", 2, 50000)

    expected = (
        "product_ID:101\n"
        "name:laptop\n"
        "quantity:2\n"
        "price:50000\n"
    )

    assert result == expected