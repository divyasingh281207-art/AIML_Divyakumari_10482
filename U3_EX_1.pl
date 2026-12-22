% A valid state: each block has one support; no block supports two blocks;
% exactly one clear top block per stack.
on(a,b). on(b,table). on(c,table).
clear(a). clear(c).
on_table(X) :- on(X,table).
above(X,Y) :- on(X,Y).
above(X,Y) :- on(X,Z), above(Z,Y).
valid_block(X) :- on(X,table); on(X,Y), atom(Y).
% Queries: ?- above(a,b). ?- on_table(b). ?- clear(c).
