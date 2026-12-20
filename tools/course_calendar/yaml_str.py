"""The yaml_str() step of tools/calendar.py."""

def yaml_str(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"') + '"'
