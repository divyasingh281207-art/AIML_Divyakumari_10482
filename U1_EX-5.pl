% marks(Student, Score).
marks(riya,92).
marks(aman,68).
marks(neha,35).
marks(karan,49).
topper(S) :- marks(S,M), M >= 85.
average(S) :- marks(S,M), M >= 50, M < 85.
fail(S) :- marks(S,M), M < 50.

% Queries: ?- topper(X). ?- average(X). ?- fail(X).
