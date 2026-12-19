import pytest

from src.user import User


class TestUserWithValidData:
    @pytest.fixture
    def user(self):
        # Arrange
        return User("John", "john@test.com", 25)

    def test_should_return_correct_name_when_created_with_valid_data(self, user):
        # Act
        result = user.get_name()
        # Assert
        assert result == "John"

    def test_should_return_correct_email_when_created_with_valid_data(self, user):
        result = user.get_email()
        assert result == "john@test.com"

    def test_should_return_correct_age_when_created_with_valid_data(self, user):
        result = user.get_age()
        assert result == 25


class TestUserWithInvalidData:
    def test_should_raise_error_when_name_is_empty(self):
        with pytest.raises(ValueError, match="Name required"):
            User("", "a@b.com", 25)

    def test_should_raise_error_when_name_is_only_whitespace(self):
        with pytest.raises(ValueError, match="Name required"):
            User("   ", "a@b.com", 25)

    def test_should_raise_error_when_email_is_invalid(self):
        with pytest.raises(ValueError, match="Invalid email"):
            User("John", "invalid", 25)

    def test_should_raise_error_when_email_is_empty(self):
        with pytest.raises(ValueError, match="Invalid email"):
            User("John", "", 25)

    def test_should_raise_error_when_age_is_negative(self):
        with pytest.raises(ValueError, match="Invalid age"):
            User("John", "a@b.com", -1)

    def test_should_raise_error_when_age_exceeds_150(self):
        with pytest.raises(ValueError, match="Invalid age"):
            User("John", "a@b.com", 200)


def test_gagal_sengaja():
    assert 1 == 2
