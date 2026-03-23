from triangulo2 import triangulo

def test1():
    assert triangulo(-2, 5, 10) == 'Medidas não formam um triangulo'

def test2():
    assert triangulo(5, 5, 2) == 'Triangulo Isosceles Estrito'

def test3():
    assert triangulo(3, 3, 3) == 'Triangulo Equilatero'

def test4():
    assert triangulo(-1,-2,-4) == 'Medidas não formam um triangulo'

def test5():
    assert triangulo(5, 4, 2) == 'Triangulo Escaleno'

def test6():
    assert triangulo(10,10,10) == "Triangulo Equilatero"

def test7():
    assert triangulo(-1, 5, 2) == 'Medidas não formam um triangulo'

def test8():
    assert triangulo(8,8,5) == 'Triangulo Isosceles Estrito'
    
