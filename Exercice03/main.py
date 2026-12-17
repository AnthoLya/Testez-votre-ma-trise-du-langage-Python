words = ["python", "programmation", "langage", "ordinateur", "apprentissage"]
voyelle_par_mot = []
for word in words:
    n = 0
    for letter in word:
        if letter in 'aeiouy':
            n += 1
    voyelle_par_mot.append((word, n))
    n = 0
print(voyelle_par_mot)
