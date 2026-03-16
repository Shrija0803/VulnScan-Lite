from scanner.scoring import calculate_score
from scanner.headers import check_headers
from scanner.ssl_check import check_ssl
from scanner.cms_detector import detect_cms


def run_scan(url):

    domain = url.replace("https://", "").replace("http://", "").split("/")[0]

    report = {
        "url": url,
        "header_scan": None,
        "ssl_scan": None,
        "cms_detection": None
    }

    # Run header check
    report["header_scan"] = check_headers(url)

    # Run SSL check
    report["ssl_scan"] = check_ssl(domain)

    # Run CMS detection
    report["cms_detection"] = detect_cms(url)

    # Calculate security score
    report["security_score"] = calculate_score(report)

    return report