"""The id of CSCI 201, the course with role `this`."""

def this_course(d):
    """The id of CSCI 201, the course with role `this`."""
    return next(c["id"] for c in d["courses"] if c["role"] == "this")
