:- use_module(library(lists)).
:- initialization(main, main).

edge(s,a,2).  edge(s,b,1).  edge(a,g,7).
edge(b,c,2).  edge(c,g,2).
h(s,3).  h(a,1).  h(b,3).  h(c,2).  h(g,0).

% Priorities use h only. Cost is recorded for comparison.
greedy([_-state([g|T],Cost)|_], _, Path, Cost) :-
    !, reverse([g|T], Path).
greedy([_-state([X|T],G)|Rest], Seen, Path, Cost) :-
    ( memberchk(X, Seen) ->
        greedy(Rest, Seen, Path, Cost)
    ; findall(H-state([Y,X|T],G1),
              (edge(X,Y,W), \+ memberchk(Y,[X|Seen]),
               h(Y,H), G1 is G+W), Children),
      append(Rest, Children, All), keysort(All, Open),
      greedy(Open, [X|Seen], Path, Cost)
    ).

main :-
    h(s,H),
    greedy([H-state([s],0)], [], P, C),
    format('Greedy path = ~w~nCost = ~w~n', [P,C]).
