% Sample rule-based legal eligibility checker; thresholds are illustrative.
person(riya,20,has_id).
person(aman,16,has_id).
person(neha,25,no_id).
voting_eligible(Name) :- person(Name,Age,has_id), Age >= 18.
driving_eligible(Name) :- person(Name,Age,has_id), Age >= 18.
needs_documents(Name) :- person(Name,_,no_id).

% Queries: ?- voting_eligible(riya). ?- driving_eligible(aman).
