import pytest
from praktikum.bun import Bun

class TestBun:
    @pytest.mark.parametrize("name", ["", "black bun", "123", "Булка", " "])
    def test_get_name(self, name):
        bun = Bun(name, 123)
        assert bun.get_name() == name

    @pytest.mark.parametrize("price", [0.1, 10000000, 20.523])
    def test_get_price(self, price):
        bun = Bun("black bun", price)
        assert bun.get_price() == price
