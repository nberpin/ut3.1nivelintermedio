"""Pruebas públicas del reto 06. No modifiques este archivo."""
from reto_06 import contar_positivos

def test_caso_1():
    assert contar_positivos([1, -2, 3, -4, 5]) == 3

def test_caso_2():
    assert contar_positivos([-1, -2, -3]) == 0

def test_caso_3():
    assert contar_positivos([1, 2, 3]) == 3

def test_caso_4():
    assert contar_positivos([0, 0, -1]) == 0

def test_caso_5():
    assert contar_positivos([]) == 0
