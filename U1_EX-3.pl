append_lists([], L, L).
append_lists([H|T], L, [H|R]) :- append_lists(T,L,R).

reverse_list([], []).
reverse_list([H|T], R) :- reverse_list(T,RT), append_lists(RT,[H],R).

member_of(X,[X|_]).
member_of(X,[_|T]) :- member_of(X,T).

list_length([],0).
list_length([_|T],N) :- list_length(T,N1), N is N1+1.

% Queries:
% ?- append_lists([1,2],[3,4],R).
% ?- reverse_list([a,b,c],R).
% ?- member_of(b,[a,b,c]).
% ?- list_length([a,b,c],N).
