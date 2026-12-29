:- use_module(library(lists)).
:- initialization(main, main).

edge(s,a,2).  edge(s,b,1).  edge(a,g,7).
edge(b,c,2).  edge(c,g,2).
h(s,3).  h(a,1).  h(b,3).  h(c,2).  h(g,0).

% The heuristic is consistent, so closed nodes stay closed.
astar([_-state([g|T],Cost)|_], _, Path, Cost) :-
    !, reverse([g|T], Path).
astar([_-state([X|T],G)|Rest], Closed, Path, Cost) :-
    ( memberchk(X, Closed) ->
        astar(Rest, Closed, Path, Cost)
    ; findall(F-state([Y,X|T],G1),
              (edge(X,Y,W), \+ memberchk(Y,[X|Closed]),
               G1 is G+W, h(Y,H), F is G1+H), Children),
      append(Rest, Children, All), keysort(All, Open),
      astar(Open, [X|Closed], Path, Cost)
    ).

main :-
    h(s,H),
    astar([H-state([s],0)], [], P, C),
    format('Optimal path = ~w~nCost = ~w~n', [P,C]).
