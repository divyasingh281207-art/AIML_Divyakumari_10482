% 4-litre and 3-litre jugs; target is 2 litres in either jug.
capacity(4,3).
move((X,Y),(4,Y)) :- X < 4.
move((X,Y),(X,3)) :- Y < 3.
move((X,Y),(0,Y)) :- X > 0.
move((X,Y),(X,0)) :- Y > 0.
move((X,Y),(NX,NY)) :- X>0, Y<3, T is min(X,3-Y), NX is X-T, NY is Y+T.
move((X,Y),(NX,NY)) :- Y>0, X<4, T is min(Y,4-X), NX is X+T, NY is Y-T.
goal((2,_)). goal((_,2)).
water_jug(Path) :- jug_bfs([[(0,0)]],Rev), reverse(Rev,Path).
jug_bfs([[S|Rest]|_],[S|Rest]) :- goal(S).
jug_bfs([P|Q],Result) :- P=[S|_],
    findall([N|P],(move(S,N),\+member(N,P)),New),
    append(Q,New,Q2), jug_bfs(Q2,Result).

% Query: ?- water_jug(Path).
