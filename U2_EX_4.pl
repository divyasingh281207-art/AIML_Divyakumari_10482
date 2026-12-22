% Symptom facts can be changed for different cases.
symptom(car, engine_wont_start).
symptom(car, clicking_sound).
diagnosis(battery_problem) :- symptom(car,engine_wont_start),
                              symptom(car,clicking_sound).
diagnosis(fuel_problem) :- symptom(car,engine_wont_start),
                           symptom(car,fuel_empty).
diagnosis(overheating) :- symptom(car,temperature_high),
                          symptom(car,coolant_low).
recommendation(battery_problem, 'Check battery charge and terminals').
recommendation(fuel_problem, 'Refill fuel and inspect fuel delivery').
recommendation(overheating, 'Stop engine and check coolant').

% Query: ?- diagnosis(D), recommendation(D,Advice).
