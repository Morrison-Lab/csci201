"""A date written short, such as Tuesday, Jan 5."""

def short_day(day):
    return f"{day:%A}, {day:%b} {day.day}"
