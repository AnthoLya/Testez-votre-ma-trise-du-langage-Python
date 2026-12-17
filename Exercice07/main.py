"""Fonction qui calcule le carré d'un nombre"""


def square(number):
    """Calcule du carré d'un nombre.

    Paramètres :
        number : le nombre à traiter.

    Retourne :
        float | int | None : le carré du nombre, ou None si le
        paramètre n'est pas un nombre.
    """
    if not isinstance(number, (float, int)):
        print("Le paramètre doit être un nombre !")
        return None
    return number*number

saisie = input("Entrez un nombre pour connaitre son carré : ")


try:
    value = float(saisie)
except ValueError:
    value = saisie

result = square(value)
if result is not None:
    print(f"Le carré de {value} est : {result}.")
