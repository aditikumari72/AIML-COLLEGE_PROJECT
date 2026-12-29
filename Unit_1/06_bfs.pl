:- use_module(library(lists)).
:- initialization(main, main).

edge(a,b).  edge(a,c).  edge(b,d).
edge(c,e).  edge(d,e).  edge(d,a).  edge(e,f).

% The head of each reversed path is its newest node.
shortest(Start, Goal, Path) :-
    bfs([[Start]], Goal, [], Backward),
    reverse(Backward, Path).

bfs([[G|T]|_], G, _, [G|T]) :- !.
bfs([[X|T]|Queue], G, Seen, Answer) :-
    ( memberchk(X, Seen) ->
        bfs(Queue, G, Seen, Answer)
    ; findall([Y,X|T], (edge(X,Y), \+ memberchk(Y,[X|Seen])), Next),
      append(Queue, Next, NewQueue),
      bfs(NewQueue, G, [X|Seen], Answer)
    ).

main :-
    ( shortest(a, f, P) ->
        length(P, N), Steps is N - 1,
        format('Shortest path = ~w~nEdges = ~w~n', [P, Steps])
    ; writeln('No path') ).
