import datetime


def anniversary(birthday, year):
    """This year's birthday — Feb 29 falls back to Feb 28 in common years."""
    try:
        return birthday.replace(year=year)
    except ValueError:
        return birthday.replace(year=year, month=2, day=28)


try:
    birthday = datetime.datetime.strptime(
        input("birthday (YYYY-MM-DD): ").strip(), "%Y-%m-%d"
    ).date()
except ValueError:
    raise SystemExit("please use the format YYYY-MM-DD, e.g. 1999-05-14")

today = datetime.date.today()

years_old = today.year - birthday.year
this_year_bday = anniversary(birthday, today.year)

if this_year_bday < today:
    # already past this year
    years_old -= 1
    next_bday = anniversary(birthday, today.year + 1)
else:
    next_bday = this_year_bday

print(f"you are {years_old} years old")

days_left = (next_bday - today).days
if days_left == 0:
    print("happy birthday! 🎂")
else:
    print(f"next birthday in {days_left} days")
