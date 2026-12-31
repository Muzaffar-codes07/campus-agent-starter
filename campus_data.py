"""Made-up campus data for the labs. Nothing here is a real CVR record.

Real class timetables and room lists need the college's written permission
first.
"""

NOTICES = [
    {"id": 1, "text": "The library closes at 5 PM on Friday and at 8 PM on "
                      "other weekdays."},
    {"id": 2, "text": "CSE-A DBMS lab exam: 19 February at 10 AM in Lab 2. "
                      "Bring your record book."},
    {"id": 3, "text": "Badminton trials: Thursday at 4 PM in the indoor "
                      "stadium."},
    {"id": 4, "text": "Canteen menu: lunch is served from 12:30 PM to 2 PM."},
    {"id": 5, "text": "Python workshop on Saturday at 10 AM in Seminar Hall 1. "
                      "Register with the CSE office."},
    {"id": 6, "text": "CSE-B Operating Systems lab exam: 22 February at 2 PM "
                      "in Lab 3."},
]


def _day(*classes):
    return [{"time": t, "subject": s, "room": r} for t, s, r in classes]


TIMETABLE = {
    "CSE-A": {
        "monday": _day(("9:00", "DBMS", "C-2"), ("10:00", "Maths", "C-2"),
                       ("13:00", "DBMS Lab", "Lab 2")),
        "tuesday": _day(("9:00", "Operating Systems", "C-2"),
                        ("11:00", "Java", "C-2")),
        "wednesday": _day(("10:00", "Maths", "C-2"), ("11:00", "DBMS", "C-2")),
        "thursday": _day(("9:00", "Java", "C-2"),
                         ("13:00", "Java Lab", "Lab 3")),
        "friday": _day(("9:00", "Operating Systems", "C-2"),
                       ("10:00", "DBMS", "C-2")),
        "saturday": _day(("9:00", "Library", "Library")),
    },
    "CSE-B": {
        "monday": _day(("9:00", "Maths", "C-3"), ("11:00", "Java", "C-3")),
        "tuesday": _day(("9:00", "DBMS", "C-3"),
                        ("13:00", "Operating Systems Lab", "Lab 3")),
        "wednesday": _day(("9:00", "Operating Systems", "C-3"),
                          ("10:00", "Maths", "C-3")),
        "thursday": _day(("10:00", "DBMS", "C-3"),
                         ("13:00", "DBMS Lab", "Lab 2")),
        "friday": _day(("9:00", "Java", "C-3"), ("11:00", "Maths", "C-3")),
        "saturday": _day(("10:00", "Library", "Library")),
    },
}
