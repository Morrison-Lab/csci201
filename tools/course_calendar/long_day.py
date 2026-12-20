"""A date written long, such as Tuesday, January 5."""

def long_day(day):
    return f"{day:%A}, {day:%B} {day.day}"
