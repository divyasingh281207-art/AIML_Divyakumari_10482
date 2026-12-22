% Run queries in SWI-Prolog.
student(riya).
student(aman).
student(neha).
course(ai).
course(python).
course(database).
enrolled(riya, ai).
enrolled(riya, python).
enrolled(aman, database).
enrolled(neha, ai).

takes_course(Student, Course) :- enrolled(Student, Course).
classmate(X, Y) :- enrolled(X, C), enrolled(Y, C), X \= Y.

% Queries:
% ?- enrolled(riya, Course).
% ?- takes_course(aman, database).
% ?- classmate(riya, neha).
