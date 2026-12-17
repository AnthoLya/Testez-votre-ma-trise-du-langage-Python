class Person:
    """Represente une personne.
    """

    def __init__(self, name, age):
        """Initialise le nom et l'age.
        """
        self.name = name
        self.age = age

    def display_details(name, age):
        """Affiche les informations de la personne.
        """
        print (f"Le salarié {name} est agé de {age} ans.")


class Employee(Person):
    """Represente un employe, qui est egalement une personne.
    """

    def __init__(self,name,age, salaire):
        """Initialise le nom, l'age et le salaire
        """
        super().__init__(name, age)
        self.salaire = salaire

    def display_details(salaire):
        """Affiche les informations de l'employe.
        """
        super().display_details()
        print (f"Salaire : {salaire} euros.")


name = input ("Entrez votre nom :")
age = input ("Entrez votre age:")
salaire = input ("Entrez votre salaire:")

employe = Employee(name, age, salaire)
employe.display_details()
