import pytest
from src.syscad import suma_lista, promedio

def test_suma_lista_vacia():
    assert suma_lista([]) == 0

def test_suma_lista_valores():
    assert suma_lista([1,2,3]) == 6

def test_promedio_basico():
    assert promedio([2,4,6]) == 4

def test_promedio_vacia():
    with pytest.raises(ValueError):
        promedio([])
