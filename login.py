def valid_login(name, password):
    return bool(name) and isinstance(password, str) and len(password) >= 8
