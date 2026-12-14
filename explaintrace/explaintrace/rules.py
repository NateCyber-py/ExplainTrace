def explain_exception(exc_type, exc_value, local_vars, code_line):
    err_name = exc_type.__name__
    msg = str(exc_value)
    if err_name == "NameError":
        missing = msg.split("'")[1]
        available = [k for k in local_vars.keys() if not k.startswith("__")]
        matches = difflib.get_close_matches(missing, available, 2, 0.6)
        if matches:
            return "Variable '" + missing + "' does not exist. Did you mean: " + str(matches)
        return "Variable '" + missing + "' does not exist. Live variables: " + str(available)
    if err_name == "KeyError":
        missing_key = msg.strip("'")
        dicts = {k: list(v.keys()) for k, v in local_vars.items() if isinstance(v, dict)}
        return "Dictionary key '" + missing_key + "' is missing. Available dictionary keys: " + str(dicts)
    if err_name == "IndexError":
        lists = {k: len(v) for k, v in local_vars.items() if isinstance(v, (list, tuple, str)) and not k.startswith("__")}
        return "Index out of range on line: " + code_line + " | Lengths of local lists/strings: " + str(lists)
    if err_name == "TypeError" and "NoneType" in msg:
        none_vars = [k for k, v in local_vars.items() if v is None and not k.startswith("__")]
        return "Tried to use a None value like a list, dict, or function. Variables currently None: " + str(none_vars)
    if err_name == "ZeroDivisionError":
        zero_vars = [k for k, v in local_vars.items() if v == 0 and not k.startswith("__")]
        return "Divided by zero on line: " + code_line + " | Variables equal to 0: " + str(zero_vars)
    clean_vars = {k: repr(v)[:50] for k, v in local_vars.items() if not k.startswith("__")}
    return err_name + ": " + msg + " | Live variables at crash: " + str(clean_vars)