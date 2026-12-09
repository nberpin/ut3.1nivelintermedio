"""Pruebas públicas del reto 05. No modifiques este archivo."""
from reto_05 import clasificar_nota

def test_caso_1():
    assert clasificar_nota(3) == 'Insuficiente'

def test_caso_2():
    assert clasificar_nota(5) == 'Suficiente'

def test_caso_3():
    assert clasificar_nota(6) == 'Bien'

def test_caso_4():
    assert clasificar_nota(8) == 'Notable'

def test_caso_5():
    assert clasificar_nota(10) == 'Sobresaliente'

def test_caso_6():
    assert clasificar_nota(12) == 'Nota no válida'

def test_caso_7():
    assert clasificar_nota(-1) == 'Nota no válida'
