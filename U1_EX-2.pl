% Arithmetic examples:
add(A,B,R) :- R is A+B.
subtract(A,B,R) :- R is A-B.
multiply(A,B,R) :- R is A*B.
divide(A,B,R) :- B =\= 0, R is A/B.

factorial(0,1).
factorial(N,F) :- N > 0, N1 is N-1, factorial(N1,F1), F is N*F1.

fibonacci(0,0).
fibonacci(1,1).
fibonacci(N,F) :- N > 1, A is N-1, B is N-2,
                  fibonacci(A,X), fibonacci(B,Y), F is X+Y.

% Queries: ?- add(5,3,R). ?- factorial(5,F). ?- fibonacci(7,F).
