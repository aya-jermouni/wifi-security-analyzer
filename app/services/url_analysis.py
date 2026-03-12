import re

def analyze_url(url: str):

    https = url.startswith("https")

    suspicious_chars = bool(re.search(r"@|//.*//", url))

    long_url = len(url) > 75

    return {
        "https": https,
        "suspicious_chars": suspicious_chars,
        "long_url": long_url
    }