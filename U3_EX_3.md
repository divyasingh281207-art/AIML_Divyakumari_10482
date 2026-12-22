# Resolution and Unification

**Goal:** Prove `Mortal(Socrates)` from:
1. `Human(Socrates)`
2. `∀x (Human(x) → Mortal(x))`

Convert implication to clause form:
- `Human(Socrates)`
- `¬Human(x) ∨ Mortal(x)`

Negate the goal:
- `¬Mortal(Socrates)`

Resolve the second clause with the negated goal using substitution `x = Socrates`:
- From `¬Human(Socrates) ∨ Mortal(Socrates)` and `¬Mortal(Socrates)`, derive `¬Human(Socrates)`.

Resolve with `Human(Socrates)`:
- Derive the empty clause `□` (contradiction).

Therefore, `Mortal(Socrates)` is proved. The unifier is `{x/Socrates}`.
