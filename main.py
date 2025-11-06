"""Fichier qui détermine si un nombre est premier"""


from math import sqrt
from doctest import testmod

#### Fonction secondaire

def isprime(p):
    """
        Retourne True si n est un nombre premier, False sinon.
        Affiche également le résultat.

        Argument:
        n -- un entier positif

        Retourne:
        bool -- True si n est premier, False sinon
        >>> isprime(2)
        True
        >>> isprime(731)
        False
    """
    if p <= 1:
        print(False)
        return False
    premier = True
    for i in range(2, round(sqrt(p) + 1)):
        if p % i == 0:
            premier = False
            break
    if not premier:
        return False
    return premier

#### Fonction principale


def main():
    """
    Test la fonction secondaire et affiche les nombres premiers jusqu'à 99
    """
    # vos appels à la fonction secondaire ici
    isprime(731)
    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    testmod()
    main()
