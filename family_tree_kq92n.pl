% База фактов о семье

% Предикаты: parent(Parent, Child), male(Person), female(Person)
% Отношения: father, mother, sibling, grandparent, aunt/uncle

% Мужчины
male(john).
male(michael).
male(david).
male(james).

% Женщины
female(eve).
female(jane).
female(lisa).
female(sarah).

% Родительские отношения
parent(john, michael).
parent(john, lisa).
parent(eve, michael).
parent(eve, lisa).
parent(michael, james).
parent(michael, sarah).
parent(jane, james).
parent(jane, sarah).

% Определение отца
father(Father, Child) :-
    parent(Father, Child),
    male(Father).

% Определение матери
mother(Mother, Child) :-
    parent(Mother, Child),
    female(Mother).

% Определение брата или сестры
sibling(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \= Y.

% Определение дедушки или бабушки
grandparent(GP, GC) :-
    parent(P, GC),
    parent(GP, P).

% Определение тети или дяди
aunt_uncle(AU, C) :-
    parent(P, C),
    sibling(AU, P).