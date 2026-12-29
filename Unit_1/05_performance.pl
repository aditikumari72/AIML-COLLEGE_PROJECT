:- initialization(main, main).

marks(aditi, 91).
marks(aman, 64).
marks(riya, 35).
marks(sana, 85).
marks(dev, 40).

% Scores are percentages. The thresholds are illustrative.
category(M, topper)  :- M >= 85, M =< 100.
category(M, average) :- M >= 40, M < 85.
category(M, fail)    :- M >= 0, M < 40.

report(Name) :-
    marks(Name, M),
    category(M, Label),
    format('~w (~w) = ~w~n', [Name, M, Label]).

main :- forall(marks(Name, _), report(Name)).
