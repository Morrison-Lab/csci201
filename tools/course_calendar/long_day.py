"""The long_day() step of tools/calendar.py."""

def long_day(day):
    return f"{day:%A}, {day:%B} {day.day}"
