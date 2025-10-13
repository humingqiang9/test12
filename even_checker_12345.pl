% Prolog predicate to check if a number is even.
% Usage: is_even(Number).
% Example: is_even(4). -> true.
%          is_even(5). -> false.

is_even(Number) :-
    % Check if the number is an integer
    integer(Number),
    % Check if the remainder of the division by 2 is zero
    0 is Number mod 2.
