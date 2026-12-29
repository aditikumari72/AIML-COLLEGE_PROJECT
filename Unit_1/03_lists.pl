:- initialization(main, main).

join([], B, B).
join([H|T], B, [H|R]) :- join(T, B, R).

rev([], Acc, Acc).
rev([H|T], Acc, R) :- rev(T, [H|Acc], R).

contains(X, [X|_]).
contains(X, [_|T]) :- contains(X, T).

size_of([], 0).
size_of([_|T], N) :- size_of(T, K), N is K + 1.

main :-
    join([1,2,3], [4,5], L),
    rev(L, [], R), size_of(L, N),
    ( contains(3, L) -> Found = yes ; Found = no ),
    format('Joined = ~w~nReversed = ~w~n', [L, R]),
    format('Contains 3? ~w~nLength = ~w~n', [Found, N]).
