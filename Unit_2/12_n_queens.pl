:- use_module(library(lists)).
:- initialization(main, main).

% Earlier columns are stored with the most recent first.
safe(_, [], _).
safe(C, [P|Rest], D) :-
    C =\= P, abs(C-P) =\= D,
    D1 is D+1, safe(C, Rest, D1).

place(0, _, Acc, Board) :- reverse(Acc, Board).
place(Left, N, Acc, Board) :-
    Left > 0, between(1, N, C),
    safe(C, Acc, 1),
    K is Left-1, place(K, N, [C|Acc], Board).

queens(N, Board) :- integer(N), N > 0, place(N,N,[],Board).

main :-
    N = 4,
    findall(B, queens(N,B), Solutions),
    length(Solutions, Count),
    format('N = ~w, solutions = ~w~n', [N,Count]),
    forall(member(Board, Solutions), writeln(Board)).
