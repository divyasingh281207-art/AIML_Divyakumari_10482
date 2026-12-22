edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(e,g). edge(f,g).
neighbors(Node, Ns) :- findall(X,edge(Node,X),A), findall(X,edge(X,Node),B), append(A,B,Ns).

bfs(Start,Goal,Path) :- bfs_queue([[Start]],Goal,Rev), reverse(Rev,Path).
bfs_queue([[Goal|Rest]|_],Goal,[Goal|Rest]).
bfs_queue([Path|Queue],Goal,Result) :-
    Path=[Node|_], neighbors(Node,Ns),
    findall([N|Path],(member(N,Ns),\+member(N,Path)),New),
    append(Queue,New,Q2), bfs_queue(Q2,Goal,Result).

% Query: ?- bfs(a,g,Path).
