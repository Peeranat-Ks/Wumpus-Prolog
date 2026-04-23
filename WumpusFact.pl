% Wumpus World Prolog Knowledge Base Template
%
% Peeranat Kongsang 202200272
% Adelaide Silverline Francis 202300155
%
% Guideline:
% 1. Keep dynamic facts here so Python can assert visited and percept data.
% 2. Add rules that infer where pits and the Wumpus cannot be.
% 3. Use is_safe/2 to represent squares proven safe for movement.

:- dynamic visited/2.
:- dynamic percept_breeze/2.
:- dynamic percept_stench/2.

% Grid boundaries for the 4x4 world.
within_grid(X, Y) :-
    X >= 1,
    X =< 4,
    Y >= 1,
    Y =< 4.

% Adjacent orthogonal squares only.
adjacent(X, Y, X1, Y) :-
    X1 is X + 1,
    within_grid(X1, Y).
adjacent(X, Y, X1, Y) :-
    X1 is X - 1,
    within_grid(X1, Y).
adjacent(X, Y, X, Y1) :-
    Y1 is Y + 1,
    within_grid(X, Y1).
adjacent(X, Y, X, Y1) :-
    Y1 is Y - 1,
    within_grid(X, Y1).

% Replace these rules with your own reasoning strategy if needed.
no_pit(X, Y) :-
    visited(A, B),
    adjacent(A, B, X, Y),
    \+ percept_breeze(A, B).

no_wumpus(X, Y) :-
    visited(A, B),
    adjacent(A, B, X, Y),
    \+ percept_stench(A, B).

is_safe(X, Y) :-
    within_grid(X, Y),
    no_pit(X, Y),
    no_wumpus(X, Y),
    \+ visited(X, Y).

% Optional placeholders for your final deductions.
possible_pit(X, Y) :-
    within_grid(X, Y),
    \+ no_pit(X, Y).

possible_wumpus(X, Y) :-
    within_grid(X, Y),
    \+ no_wumpus(X, Y).