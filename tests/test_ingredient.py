import pytest
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING

class TestIngredient:

    @pytest.mark.parametrize("price", [10, 0.1, 10.55])
    def test_get_price(self, price):
        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", price)
        assert ingredient.get_price() == price

    @pytest.mark.parametrize("name", ["", "hot sauce", " ", "Соус", 123])
    def test_get_name(self, name):
        ingredient = Ingredient(INGREDIENT_TYPE_FILLING, name, 10)
        assert ingredient.get_name() == name

    @pytest.mark.parametrize("type", [INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING])
    def test_get_type(self, type):
        ingredient = Ingredient(type, "hot sauce", 10)
        assert ingredient.get_type() == type
