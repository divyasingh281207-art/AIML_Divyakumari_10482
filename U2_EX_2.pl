edge(a,b). edge(a,c). edge(b,d). edge(b,e). edge(c,f). edge(e,g). edge(f,g).
neighbors(Node,Ns) :- findall(X,edge(Node,X),A), findall(X,edge(X,Node),B), append(A,B,Ns).

dfs(Start,Goal,Path) :- dfs_path(Start,Goal,[Start],Rev), reverse(Rev,Path).
dfs_path(Goal,Goal,Visited,Visited).
dfs_path(Node,Goal,Visited,Path) :-
    neighbors(Node,Ns), member(Next,Ns), \+ member(Next,Visited),
    dfs_path(Next,Goal,[Next|Visited],Path).

% Query: ?- dfs(a,g,Path).
