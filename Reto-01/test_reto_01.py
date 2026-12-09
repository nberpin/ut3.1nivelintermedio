"""Pruebas públicas del reto 01. No modifiques este archivo."""
from reto_01 import ejecutar_operacion

def test_caso_1():
    assert ejecutar_operacion('sumar', 8, 3) == 11

def test_caso_2():
    assert ejecutar_operacion('restar', 8, 3) == 5

def test_caso_3():
    assert ejecutar_operacion('multiplicar', 8, 3) == 24

def test_caso_4():
    assert ejecutar_operacion('dividir', 8, 2) == 4.0

def test_caso_5():
    assert ejecutar_operacion('dividir', 8, 0) == 'No se puede dividir entre cero'

def test_caso_6():
    assert ejecutar_operacion('potencia', 8, 3) == 'Operación no válida'
