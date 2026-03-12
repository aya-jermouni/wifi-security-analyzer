from fastapi import APIRouter
from app.models.schemas import URLRequest
from app.services.url_analysis import analyze_url
from app.services.ssl_analysis import check_ssl
from app.services.dns_analysis import check_dns
from app.services.scoring import calculate_score

router = APIRouter()

@router.post("/analyze")
def analyze(request: URLRequest):

    # URL analysis
    url_result = analyze_url(request.url)

    # SSL certificate analysis
    ssl_result = check_ssl(request.url)

    # DNS analysis
    dns_result = check_dns(request.url)

    # Risk scoring
    score = calculate_score(url_result, ssl_result)

    # Classification
    if score < 30:
        classification = "SAFE"
    elif score < 60:
        classification = "SUSPICIOUS"
    else:
        classification = "DANGEROUS"

    return {
        "url_analysis": url_result,
        "ssl_analysis": ssl_result,
        "dns_analysis": dns_result,
        "risk_score": score,
        "classification": classification
    }