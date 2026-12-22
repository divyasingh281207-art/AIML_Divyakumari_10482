% timetable(Day, Time, Faculty, Subject, Room).
timetable(monday, '09:00', 'Dr Rao', ai, SA101).
timetable(monday, '10:00', 'Ms Sen', python, SA102).
timetable(tuesday, '09:00', 'Dr Khan', database, SA103).
timetable(wednesday, '11:00', 'Dr Rao', ai, SA101).
teaches(Faculty, Subject) :- timetable(_,_,Faculty,Subject,_).
faculty_in_room(Room, Faculty) :- timetable(_,_,Faculty,_,Room).
class_at(Day, Time, Subject, Room) :- timetable(Day,Time,_,Subject,Room).

% Queries:
% ?- timetable(monday,_,Faculty,Subject,Room).
% ?- teaches('Dr Rao', Subject).
% ?- faculty_in_room(SA101, Faculty).
