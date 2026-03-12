def calculate_score(url_result, ssl_result):

    score = 0

    if not url_result["https"]:
        score += 40

    if url_result["suspicious_chars"]:
        score += 30

    if not ssl_result["ssl_valid"]:
        score += 40

    return score