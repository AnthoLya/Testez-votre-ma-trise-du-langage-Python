"""Calcul de la moyenne d'une liste de nombres."""


def calculate_average(numbers):
    """Calcule la moyenne d'une liste de nombres.

    Paramètres :
        numbers (list[int | float]) : les nombres à traiter.

    Retourne :
        float | None : la moyenne, ou None si la liste est vide.
    """
    total = 0
    if not numbers:
        print("Liste vide"  )
        return None
    for number in numbers:
        total += number
    return total / len(numbers)

numbers = [10, 20, 30, 40, 50]
average = calculate_average(numbers)
print("La moyenne est :", average)
