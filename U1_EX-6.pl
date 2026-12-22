connected(delhi,agra).
connected(agra,jaipur).
connected(delhi,kanpur).
connected(kanpur,lucknow).
connected(lucknow,varanasi).
connected(jaipur,udaipur).
connected(X,Y) :- connected(Y,X).

route(Start,Goal,Path) :- route_help(Start,Goal,[Start],Rev), reverse(Rev,Path).
route_help(Goal,Goal,Visited,Visited).
route_help(Current,Goal,Visited,Path) :-
    connected(Current,Next), \+ member(Next,Visited),
    route_help(Next,Goal,[Next|Visited],Path).

% Query: ?- route(delhi,varanasi,Path).
