:- use_module(library(lists)).
:- initialization(main, main).

score(X, F) :- F is 25 - (X-5)*(X-5).

neighbor(X, Y) :-
    member(Step, [-1,1]), Y is X+Step,
    between(0, 10, Y).

climb(X, [X|Tail], Peak) :-
    score(X, F),
    findall(S-Y, (neighbor(X,Y), score(Y,S)), Options),
    keysort(Options, Sorted), last(Sorted, Best-Next),
    ( Best > F -> climb(Next, Tail, Peak)
    ; Tail = [], Peak = X ).

main :-
    climb(1, Path, X), score(X,F),
    format('Visited = ~w~nMaximum at x = ~w, f(x) = ~w~n',
           [Path,X,F]).
