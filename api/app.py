from fastapi import FastAPI
from scanner.port_scanner import scan_ports
from scanner.headers import check_headers
from scanner.ssl_check import check_ssl
from scanner.cms_detector import detect_cms

from urllib.parse import urlparse

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Vulnerability Scanner API"}

@app.get("/scan")
def scan(url: str):

    parsed = urlparse(url)
    host = parsed.netloc

    ports = scan_ports(host)
    headers = check_headers(url)
    ssl_info = check_ssl(host)
    cms = detect_cms(url)

    return {
        "url": url,
        "open_ports": ports,
        "header_scan": headers,
        "ssl_scan": ssl_info,
        "cms_detection": cms
    }