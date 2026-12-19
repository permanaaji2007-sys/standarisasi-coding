import pytest

from src.shopping_cart import ShoppingCart


@pytest.fixture
def cart():
    return ShoppingCart()


class TestAddItem:
    def test_should_add_item_when_valid_item_given(self, cart):
        # Arrange
        item = {"name": "Book", "price": 50000}
        # Act
        cart.add_item(item)
        # Assert
        assert len(cart.items) == 1
        assert cart.items[0]["name"] == "Book"

    def test_should_increment_quantity_when_same_item_added_twice(self, cart):
        cart.add_item({"name": "Book", "price": 50000})
        cart.add_item({"name": "Book", "price": 50000})
        assert cart.items[0]["quantity"] == 2

    def test_should_raise_error_when_item_has_no_name(self, cart):
        with pytest.raises(ValueError, match="Invalid item"):
            cart.add_item({"price": 1000})

    def test_should_raise_error_when_price_is_negative(self, cart):
        with pytest.raises(ValueError, match="Price cannot be negative"):
            cart.add_item({"name": "X", "price": -1})


class TestRemoveItem:
    def test_should_remove_item_when_existing_item_name_given(self, cart):
        cart.add_item({"name": "Book", "price": 50000})
        cart.remove_item("Book")
        assert len(cart.items) == 0

    def test_should_raise_error_when_removing_non_existent_item(self, cart):
        with pytest.raises(ValueError, match="Item not found"):
            cart.remove_item("Ghost")


class TestCalculateSubtotal:
    def test_should_return_zero_when_cart_is_empty(self, cart):
        assert cart.calculate_subtotal() == 0

    def test_should_sum_price_times_quantity_when_cart_has_items(self, cart):
        cart.add_item({"name": "Book", "price": 50000, "quantity": 2})
        cart.add_item({"name": "Pen", "price": 10000})
        assert cart.calculate_subtotal() == 110000


class TestCalculateTotal:
    def test_should_return_subtotal_when_no_discount_and_no_tax(self, cart):
        cart.add_item({"name": "Book", "price": 100000})
        assert cart.calculate_total() == 100000

    def test_should_apply_discount_when_discount_rate_given(self, cart):
        cart.add_item({"name": "Book", "price": 100000})
        assert cart.calculate_total(0.1) == 90000

    def test_should_apply_discount_then_tax_when_both_given(self, cart):
        cart.add_item({"name": "Book", "price": 100000})
        # 100000 * 0.9 = 90000, * 1.11 = 99900
        assert cart.calculate_total(0.1, 0.11) == 99900

    def test_should_raise_error_when_discount_out_of_range(self, cart):
        with pytest.raises(ValueError, match="Invalid discount rate"):
            cart.calculate_total(1.5)

    def test_should_raise_error_when_tax_out_of_range(self, cart):
        with pytest.raises(ValueError, match="Invalid tax rate"):
            cart.calculate_total(0, -0.1)


class TestGetItemCount:
    def test_should_return_zero_when_cart_is_empty(self, cart):
        assert cart.get_item_count() == 0

    def test_should_sum_all_quantities_when_cart_has_items(self, cart):
        cart.add_item({"name": "A", "price": 1, "quantity": 3})
        cart.add_item({"name": "B", "price": 1, "quantity": 2})
        assert cart.get_item_count() == 5


class TestClear:
    def test_should_empty_the_cart_when_clear_called(self, cart):
        cart.add_item({"name": "A", "price": 1})
        cart.clear()
        assert len(cart.items) == 0
