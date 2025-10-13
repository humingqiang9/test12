% Prolog predicate to check if a number is even.
% The predicate succeeds if the number is even, and fails otherwise.
is_even(Number) :-
    0 is Number mod 2.
