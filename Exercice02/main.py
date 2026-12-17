students = {
    'Alice': {
         'Mathematiques': 90,
         'Francais': 80,
         'Histoire': 95
    },
    'Bob': {
         'Mathematiques': 75,
         'Francais': 85,
         'Histoire': 70
    },
     'Charlie': {
         'Mathematiques': 88,
         'Francais': 92,
         'Histoire': 78
     }
}
input_student = input("Entrez le nom de l'étudiant (Alice, Bob, Charlie): ")
if input_student in students:
    student_grades = students[input_student]
    print(f"Notes de {input_student}:")
    for subject, grade in student_grades.items():
        print(f"{subject}: {grade}")
    moyenne = sum(student_grades.values()) / len(student_grades)
    print(f"La moyenne de {input_student} est : {moyenne:.2f}")
else:
    print(f"L'étudiant {input_student} n'existe pas dans la liste.")

