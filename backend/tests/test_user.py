import pytest
from pydantic import ValidationError
from user_backend.schemas.user import CreateUser, UserInfo, UpdateUser


def test_create_user_valid():
    user = CreateUser(name="Ivan", age=20)
    assert user.name == "Ivan"
    assert user.age == 20
    assert user.male is True


def test_create_user_invalid_age():
    with pytest.raises(ValidationError):
        CreateUser(name="Ivan", age="not_a_number")


def test_user_info():
    info = UserInfo(id=1, name="Anna", age=22, male=False)
    assert info.id == 1
    assert info.male is False


def test_update_user_partial():
    upd = UpdateUser(age=25)
    assert upd.age == 25
    assert upd.name is None
