:- initialization(main, main).

factorial(0, 1).
factorial(N, F) :-
    N > 0, M is N - 1,
    factorial(M, Prev),
    F is N * Prev.

% A and B are consecutive Fibonacci numbers.
series(0, _, _, []).
series(N, A, B, [A|Rest]) :-
    N > 0, M is N - 1, C is A + B,
    series(M, B, C, Rest).

main :-
    A = 12, B = 3,
    Sum is A+B, Diff is A-B, Prod is A*B,
    format('Sum = ~w, difference = ~w, product = ~w~n',
           [Sum, Diff, Prod]),
    ( B =:= 0 -> writeln('Division is undefined')
    ; Q is A/B, format('Quotient = ~2f~n', [Q]) ),
    factorial(5, F), series(8, 0, 1, L),
    format('5! = ~w~nFirst 8 terms = ~w~n', [F, L]).
