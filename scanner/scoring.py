def calculate_score(scan_report):

    score = 100

    header_scan = scan_report["header_scan"]
    ssl_scan = scan_report["ssl_scan"]

    # Deduct for missing headers
    for header in header_scan["failed"]:
        score -= 10

    # Deduct if SSL invalid
    if not ssl_scan["ssl_valid"]:
        score -= 20

    # Deduct if certificate expiring soon
    if ssl_scan["ssl_valid"] and ssl_scan["days_left"] < 30:
        score -= 10

    # Ensure score not negative
    if score < 0:
        score = 0

    return score