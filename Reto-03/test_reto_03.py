"""Pruebas públicas del reto 03. No modifiques este archivo."""
from reto_03 import comprobar_pin_ilimitado

def test_caso_1():
    assert comprobar_pin_ilimitado(['1111', '2468', '0000']) == 'Acceso permitido'

def test_caso_2():
    assert comprobar_pin_ilimitado(['1111', '2222', '3333', '2468']) == 'Acceso permitido'

def test_caso_3():
    assert comprobar_pin_ilimitado(['1111', '2222', '3333']) == 'Cuenta bloqueada'

def test_caso_4():
    assert comprobar_pin_ilimitado([]) == 'Cuenta bloqueada'
