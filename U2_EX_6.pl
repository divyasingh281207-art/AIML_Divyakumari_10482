% Simple console-free Tic-Tac-Toe move selector.
% Board is a list of 9 cells: x, o, or empty.
winning([A,B,C],P) :- A=P,B=P,C=P.
line(B,P) :- nth1(I,B,P), nth1(J,B,P), nth1(K,B,P),
    I<J,J<K, (I=:=1,J=:=2,K=:=3; I=:=4,J=:=5,K=:=6; I=:=7,J=:=8,K=:=9;
    I=:=1,J=:=4,K=:=7; I=:=2,J=:=5,K=:=8; I=:=3,J=:=6,K=:=9;
    I=:=1,J=:=5,K=:=9; I=:=3,J=:=5,K=:=7).
winning_board(B,P) :- line(B,P).
available(B,I) :- nth1(I,B,empty).
choose_move(B,Player,I) :- available(B,I), replace_nth(B,I,Player,NB),
    (winning_board(NB,Player) -> ! ; true).
replace_nth([_|T],1,X,[X|T]).
replace_nth([H|T],N,X,[H|R]) :- N>1,N1 is N-1,replace_nth(T,N1,X,R).

% Query: ?- choose_move([x,o,empty,empty,x,empty,o,empty,empty],x,I).
