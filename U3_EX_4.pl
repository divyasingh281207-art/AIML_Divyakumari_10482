% Semantic network facts.
is_a(robin,bird).
is_a(bird,animal).
has_property(bird,feathers).
has_property(animal,alive).

% Forward-style inference: properties inherited through is_a links.
inherits(X,P) :- has_property(X,P).
inherits(X,P) :- is_a(X,Y), inherits(Y,P).

% Backward query: ask whether a class/member has a property.
% Queries: ?- inherits(robin,feathers). ?- inherits(robin,alive).
