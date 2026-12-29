:- use_module(library(random)).
:- use_module(library(lists)).
:- initialization(main, main).

score(X, F) :- F is max(6-(X-2)^2, 10-(X-7)^2).
near(X, Y) :- member(D, [-1,1]), Y is X+D, between(0,9,Y).

hill(X, Peak) :-
    score(X, F),
    ( near(X,Y), score(Y,G), G > F -> hill(Y, Peak)
    ; Peak = X ).

% Keep the best point, even if a later step goes downhill.
anneal(0, _, _, Best, Best) :- !.
anneal(N, X, T, Best, Answer) :-
    findall(Y, near(X,Y), Options), random_member(Z, Options),
    score(X,F), score(Z,G), Delta is G-F,
    ( (Delta >= 0 ; random_float < exp(Delta/T)) ->
        Next = Z
    ; Next = X ),
    score(Next,V), score(Best,B),
    ( V > B -> NewBest = Next ; NewBest = Best ),
    M is N-1, T1 is T*0.98,
    anneal(M, Next, T1, NewBest, Answer).

main :-
    set_random(seed(42)),
    hill(0,H), score(H,F),
    anneal(200,0,10.0,0,A), score(A,G),
    format('Hill climbing     x = ~w, score = ~w~n', [H,F]),
    format('Annealing best    x = ~w, score = ~w~n', [A,G]).
