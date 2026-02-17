import pytest


class TestProducts:

    def test_product_check_quantity(self, product):
        assert product.check_quantity(999) is True
        assert product.check_quantity(1000) is True

    def test_product_check_more_than_available(self, product):
        assert product.check_quantity(1001) is False

    def test_product_buy(self, product):
        init_quantity = product.quantity

        product.buy(100)
        assert product.quantity == init_quantity - 100

    def test_product_buy_more_than_available(self, product):
        with pytest.raises(ValueError):
            product.buy(1001)

    def test_product_buy_negative_quantity(self, product):
        with pytest.raises(ValueError):
            product.buy(-1)


class TestCart:

    def test_add_product(self, cart, product):
        cart.add_product(product, buy_count=2)

        assert cart.products[product] == 2

    def test_add_negative_quantity_product(self, cart, product):
        with pytest.raises(ValueError):
            cart.add_product(product, buy_count=-5)

    def test_add_same_product_twice(self, cart, product):
        cart.add_product(product)
        cart.add_product(product, buy_count=3)

        assert cart.products[product] == 4

    def test_remove_product_completely(self, cart, product):
        cart.add_product(product, buy_count=2)
        cart.remove_product(product)

        assert product not in cart.products

    def test_remove_product_partially(self, cart, product):
        cart.add_product(product, buy_count=5)
        cart.remove_product(product, remove_count=2)

        assert cart.products[product] == 3

    def test_remove_negative_quantity_product(self, cart, product):
        with pytest.raises(ValueError):
            cart.remove_product(product, remove_count=-3)

    def test_clear_cart(self, cart, product):
        cart.add_product(product, buy_count=3)
        cart.clear()

        assert cart.products == {}

    def test_get_total_price(self, cart, product):
        cart.add_product(product, buy_count=3)

        assert cart.get_total_price() == 300

    def test_cart_buy(self, cart, product):
        cart.add_product(product, buy_count=4)

        cart.buy()

        assert product.quantity == 996
        assert cart.products == {}

    def test_cart_buy_not_enough_products(self, cart, product):
        cart.add_product(product, buy_count=2000)

        with pytest.raises(ValueError):
            cart.buy()
