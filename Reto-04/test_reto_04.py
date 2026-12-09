"""Pruebas públicas del reto 04. No modifiques este archivo."""
from reto_04 import buscar_numero

def test_caso_1():
    assert buscar_numero([2, 4, 6, 8], 6) == 'Número encontrado'

def test_caso_2():
    assert buscar_numero([1, 3, 5, 7], 2) == 'Número no encontrado'

def test_caso_3():
    assert buscar_numero([10], 10) == 'Número encontrado'

def test_caso_4():
    assert buscar_numero([], 5) == 'Número no encontrado'
