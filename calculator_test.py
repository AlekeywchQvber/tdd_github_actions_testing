import pytest
#from calculator_green import addieren, subtrahieren
#from calculator_blue import addieren, subtrahieren
from calculator_red import addieren, subtrahieren

def test_addieren():

    assert addieren(2,2) == 4               # Standard-Test
    assert addieren(0, 0) == 0              # Rand-Test 1
    assert addieren(-15, -15) == -30        # Rand-Test 2
    with pytest.raises(TypeError):          # False-Test 1
        assert addieren("4", 4)
    with pytest.raises(TypeError):          # False-Test 2
        assert addieren(None, 5)

def test_subtrahieren():

    assert subtrahieren(2,2) == 0           # Standard-Test
    assert subtrahieren(0, 0) == 0          # Rand-Test 1
    assert subtrahieren(-15, -15) == 0      # Rand-Test 2
    with pytest.raises(TypeError):          # False-Test 1
        assert subtrahieren("4", 4)
    with pytest.raises(TypeError):          # False-Test 2
        assert subtrahieren(None, 5)