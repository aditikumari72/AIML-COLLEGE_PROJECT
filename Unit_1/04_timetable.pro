% Classic Visual Prolog 5.x
DOMAINS
    weekday = symbol
    subject = symbol
    faculty = symbol
    room = symbol
PREDICATES
    nondeterm lesson(weekday, integer, subject, faculty, room)
CLAUSES
    lesson(monday, 9, aiml, meera, r101).
    lesson(monday, 11, python, ravi, lab2).
    lesson(tuesday, 10, maths, kabir, r203).
    lesson(wednesday, 9, python, ravi, lab1).
GOAL
    lesson(monday, 9, aiml, Teacher, _),
    write("AI/ML teacher on Monday at 9 = ", Teacher), nl,
    lesson(monday, 11, Topic, _, lab2),
    write("Subject in lab2 on Monday at 11 = ", Topic), nl,
    lesson(tuesday, 10, _, kabir, Place),
    write("Kabir's room on Tuesday at 10 = ", Place), nl.
