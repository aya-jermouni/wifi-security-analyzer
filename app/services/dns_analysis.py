import dns.resolver
from urllib.parse import urlparse

def check_dns(url):

    domain = urlparse(url).hostname

    try:
        answers = dns.resolver.resolve(domain, 'A')
        ips = [str(rdata) for rdata in answers]

        return {
            "domain": domain,
            "ips": ips
        }

    except Exception:
        return {
            "domain": domain,
            "ips": [],
            "error": "DNS resolution failed"
        }