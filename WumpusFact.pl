parent(john, mary).
parent(mary, alice).

grandparent(X, Z) :-
    parent(X, Y),
    parent(Y, Z).