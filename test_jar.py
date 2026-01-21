from jar import Jar
import pytest

def test_init():
    # Test default initialization
    jar = Jar()
    assert jar.capacity == 12
    # Test custom capacity
    jar2 = Jar(5)
    assert jar2.capacity == 5

def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5
    # Expect ValueError if depositing too many
    with pytest.raises(ValueError):
        jar.deposit(10)

def test_withdraw():
    jar = Jar()
    jar.deposit(10)
    jar.withdraw(5)
    assert jar.size == 5
    # Expect ValueError if withdrawing too many
    with pytest.raises(ValueError):
        jar.withdraw(6)