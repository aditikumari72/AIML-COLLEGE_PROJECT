% SWI-Prolog equivalent of the Visual Prolog enrollment example.
:- initialization(main, main).

enrolled(aditi, aiml).
enrolled(aditi, python).
enrolled(riya, aiml).
enrolled(aman, python).

classmates(A, B, Subject) :-
    enrolled(A, Subject),
    enrolled(B, Subject),
    A \= B.

main :-
    classmates(aditi, riya, Subject),
    format('Aditi and Riya share ~w~n', [Subject]).
