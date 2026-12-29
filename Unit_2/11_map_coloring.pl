:- use_module(library(lists)).
:- initialization(main, main).

% Each border occurs once. Tasmania has no land border.
border(wa,nt).  border(wa,sa).   border(nt,sa).
border(nt,q).   border(sa,q).    border(sa,nsw).
border(sa,v).   border(q,nsw).   border(nsw,v).

adjacent(X,Y) :- border(X,Y).
adjacent(X,Y) :- border(Y,X).

paint([], Done, Map) :- reverse(Done, Map).
paint([R|Rest], Done, Map) :-
    member(Color, [red,green,blue]),
    \+ (member(Other-Color, Done), adjacent(R,Other)),
    paint(Rest, [R-Color|Done], Map).

main :-
    once(paint([wa,nt,sa,q,nsw,v,t], [], Result)),
    forall(member(Region-C, Result),
           format('~w = ~w~n', [Region,C])).
