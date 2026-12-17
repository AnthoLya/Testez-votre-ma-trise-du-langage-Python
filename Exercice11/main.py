"""Gestion d'un compte bancaire."""


class BankAccount:
    """Représente un compte bancaire."""

    def __init__(self, account_holder, balance=0.0):
        """Initialise le titulaire et le solde.

        Un solde initial négatif lève une ValueError.
        """
        if balance < 0:
            raise ValueError("Le solde initial ne peut pas être négatif.")
        self.account_holder = account_holder
        self.balance = float(balance)

    def deposit(self, amount):
        """Ajoute un montant strictement positif au solde."""
        if amount <= 0:
            print("Le montant à déposer doit être positif.")
            return
        self.balance += amount

    def withdraw(self, amount):
        """Retire un montant positif si le solde est suffisant."""
        if amount <= 0:
            print("Le montant à retirer doit être positif.")
            return
        if amount > self.balance:
            print("Solde insuffisant.")
            return
        self.balance -= amount

    def display_balance(self):
        """Affiche le titulaire et le solde du compte."""
        print(f"Titulaire : {self.account_holder}, solde : {self.balance:.2f} €")
