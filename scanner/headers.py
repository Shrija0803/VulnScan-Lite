import requests
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def check_headers(url):

    result = {
        "passed": [],
        "failed": []
    }

    try:
        response = requests.get(url, verify=False, timeout=10)

        headers = response.headers

        security_headers = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "Strict-Transport-Security"
        ]

        for header in security_headers:
            if header in headers:
                result["passed"].append(header)
            else:
                result["failed"].append(header)

        return result

    except Exception as e:
        return {"error": str(e)}