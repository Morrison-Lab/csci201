"""A double-quoted YAML string, with backslashes and quotes escaped."""

def yaml_str(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"') + '"'
