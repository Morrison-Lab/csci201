"""The short_day() step of tools/calendar.py."""

def short_day(day):
    return f"{day:%A}, {day:%b} {day.day}"
