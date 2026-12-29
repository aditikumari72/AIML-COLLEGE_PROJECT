% SWI-Prolog equivalent of the Visual Prolog timetable example.
:- initialization(main, main).

lesson(monday, 9, aiml, meera, r101).
lesson(monday, 11, python, ravi, lab2).
lesson(tuesday, 10, maths, kabir, r203).
lesson(wednesday, 9, python, ravi, lab1).

main :-
    lesson(monday, 9, aiml, Teacher, _),
    format('AI/ML teacher on Monday at 9 = ~w~n', [Teacher]),
    lesson(monday, 11, Topic, _, lab2),
    format('Subject in lab2 on Monday at 11 = ~w~n', [Topic]),
    lesson(tuesday, 10, _, kabir, Place),
    format('Kabir''s room on Tuesday at 10 = ~w~n', [Place]).
