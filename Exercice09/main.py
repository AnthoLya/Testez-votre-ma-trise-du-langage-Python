# Test de la classe Rectangle


class Rectangle():
    """Represente un rectangle
    """

    def __init__(self, width, length):
        """Initialisation de la largeur et la longueur.
        """
        self.width = width
        self.length = length

    def calculate_area(self):
        """Retourne l'aire du rectangle."""
        return self.width * self.length

    def calculate_perimeter(self):
        """Retourne le périmètre du rectangle."""
        return 2 * (self.width + self.length)

rectangle = Rectangle(5, 3) # 5:width & 3:length
print("Largeur:", rectangle.width)
print("Longueur:", rectangle.length)
print("Périmètre:", rectangle.calculate_perimeter())
print("Aire:", rectangle.calculate_area())
