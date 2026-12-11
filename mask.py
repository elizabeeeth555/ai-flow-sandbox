def mask_api_key(key):
    """APIキーを伏せ字にする（CALC-009）。"""
    if not isinstance(key, str):
        raise TypeError("key must be a str")
    if len(key) >= 8:
        return "*" * (len(key) - 4) + key[-4:]
    return "*" * len(key)
