% База фактов Prolog о семье

% Предикаты для указания пола
male(иван).
male(андрей).
male(павел).
female(мария).
female(ольга).
female(анна).

% Предикаты для указания родительских отношений (parent(X, Y) означает X - родитель Y)
parent(иван, ольга).
parent(иван, павел).
parent(мария, ольга).
parent(мария, павел).
parent(андрей, анна).
parent(ольга, анна).

% Предикат для указания брака (married(X, Y) означает X женат на Y)
married(иван, мария).
married(андрей, ольга).

% Правило для определения ребенка (child(X, Y) означает X - ребенок Y)
child(X, Y) :- parent(Y, X).

% Правило для определения бабушки (grandmother(X, Y) означает X - бабушка Y)
grandmother(X, Y) :- female(X), parent(X, Z), parent(Z, Y).

% Правило для определения дедушки (grandfather(X, Y) означает X - дедушка Y)
grandfather(X, Y) :- male(X), parent(X, Z), parent(Z, Y).