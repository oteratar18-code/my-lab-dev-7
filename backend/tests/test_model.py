from user_backend.models.user import User


def test_user_orm_model():
    user = User(name="Alex", age=30, male=True)
    assert user.name == "Alex"
    assert user.age == 30
    assert user.male is True
