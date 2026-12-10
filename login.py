def valid_login(name, password):
    return bool(name) and len(password) >= 8
