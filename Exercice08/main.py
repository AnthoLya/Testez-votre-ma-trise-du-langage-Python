"""Creer une fonction log_decorator pour entourer une fonction sans argument."""


def log_decorator(func):
    """Entoure la fonction sans argument avec 2 messages.

    Parametres:
        func () : la fonction a décorer

    Retourne:
        wrapper : la fonction décorée.
    """
    def wrapper():
        print(f"Cette fonction {func.__name__} n'a pas d'argument et va etre éxécutée.")
        func()
        print(f"la fonction {func.__name__} a été exécutée.")
    return wrapper


@log_decorator
def function_test():
    """Affiche un message"""
    print("Cette fonction ne prend pas d'arguments.")


function_test()
