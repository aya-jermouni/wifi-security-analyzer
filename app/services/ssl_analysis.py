import ssl
import socket
from urllib.parse import urlparse

def check_ssl(url):

    hostname = urlparse(url).hostname

    context = ssl.create_default_context()

    try:
        with socket.create_connection((hostname, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()

        return {
            "ssl_valid": True,
            "issuer": cert.get("issuer"),
            "expires": cert.get("notAfter")
        }

    except Exception:
        return {
            "ssl_valid": False
        }