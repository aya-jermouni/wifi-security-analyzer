from pydantic import BaseModel

class URLRequest(BaseModel):
    url: str
    network_security: str | None = None
    dns_status: str | None = None