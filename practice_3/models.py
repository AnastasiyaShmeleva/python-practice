class Product:
    """
    Класс продукта
    """

    def __init__(self, name: str, price: float, description: str, quantity: int):
        self.name = name
        self.price = price
        self.description = description
        self.quantity = quantity

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.description == other.description

    def check_quantity(self, quantity) -> bool:
        """
        True если количество продукта больше или равно запрашиваемому и False в обратном случае
        """
        return self.quantity >= quantity

    def buy(self, quantity):
        """
        Проверка количества продукта методом check_quantity
        Если продуктов не хватает, то исключение ValueError
        """
        if quantity <= 0:
            raise ValueError("Количество должно быть положительным")

        if not self.check_quantity(quantity):
            raise ValueError(
                f"Недостаточно товара '{self.name}'. "
                f"Запрошено: {quantity}, доступно: {self.quantity}"
            )

        self.quantity -= quantity

    def __hash__(self):
        return hash((self.name, self.description))


class Cart:
    """
    Класс корзины. В нем хранятся продукты, которые пользователь хочет купить.
    """

    # Словарь продуктов и их количество в корзине
    products: dict[Product, int]

    def __init__(self):
        # По-умолчанию корзина пустая
        self.products = {}

    def add_product(self, product: Product, buy_count=1):
        """
        Метод добавления продукта в корзину.
        Если продукт уже есть в корзине, то увеличиваем количество
        """
        if buy_count <= 0:
            raise ValueError("Количество должно быть положительным")

        self.products[product] = self.products.get(product, 0) + buy_count

    def remove_product(self, product: Product, remove_count=None):
        """
        Метод удаления продукта из корзины.
        Если remove_count не передан, то удаляется вся позиция
        Если remove_count больше, чем количество продуктов в позиции, то удаляется вся позиция
        """
        if remove_count is not None and remove_count <= 0:
            raise ValueError("Количество должно быть положительным")

        if product not in self.products:
            return

        if remove_count is None or remove_count >= self.products[product]:
            del self.products[product]
        else:
            self.products[product] -= remove_count

    def clear(self):
        self.products.clear()

    def get_total_price(self) -> float:
        return sum(
            product.price * count
            for product, count in self.products.items()
        )

    def buy(self):
        """
        Метод покупки.
        Если товаров не хватает на складе, исключение ValueError
        """
        for product, buy_count in self.products.items():
            if not product.check_quantity(buy_count):
                raise ValueError(
                    f"Недостаточно товара '{product.name}'. "
                    f"Запрошено: {buy_count}, доступно: {product.quantity}"
                )

        for product, buy_count in self.products.items():
            product.buy(buy_count)

        self.clear()
