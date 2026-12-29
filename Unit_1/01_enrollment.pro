% Classic Visual Prolog 5.x
DOMAINS
    learner = symbol
    course = symbol
PREDICATES
    nondeterm enrolled(learner, course)
    nondeterm classmates(learner, learner, course)
CLAUSES
    enrolled(aditi, aiml).
    enrolled(aditi, python).
    enrolled(riya, aiml).
    enrolled(aman, python).

    classmates(A, B, Subject) :-
        enrolled(A, Subject),
        enrolled(B, Subject),
        A <> B.
GOAL
    classmates(aditi, riya, Subject),
    write("Aditi and Riya share ", Subject), nl.
