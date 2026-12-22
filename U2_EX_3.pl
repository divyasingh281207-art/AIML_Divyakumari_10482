% Maximize f(x) = -(x-5)^2 + 25 over integer x in [0,10].
value(X,Y) :- Y is -((X-5)*(X-5))+25.
best_neighbor(X,N) :-
    X1 is max(0,X-1), X2 is min(10,X+1),
    value(X,Y), value(X1,Y1), value(X2,Y2),
    (Y1 > Y, Y1 >= Y2 -> N=X1 ; Y2 > Y -> N=X2 ; N=X).
hill_climb(X,Best) :- best_neighbor(X,N),
    (N =:= X -> Best=X ; hill_climb(N,Best)).

% Query: ?- hill_climb(0,Best), value(Best,Score).
