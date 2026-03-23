def triangulo(n1, n2, n3):
    if n1 == n2 and n2 == n3:
        return "Triangulo Equilatero"
    elif n1 >= n2 + n3 or n2 >= n1 + n3 or n3 >= n1 + n2:
        return "Medidas não formam um triangulo"
    elif n1 == n2 or n1 == n3:
        return "Triangulo Isosceles Estrito"
    else:
        return "Triangulo Escaleno"