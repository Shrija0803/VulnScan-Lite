Project Name: VulnScan Lite – On-Demand Web Vulnerability Scanner

Presented by:
Shrija Chalke
shrijachalke@gmail.com

(Cybersecurity)

Description:
VulnScan Lite is a lightweight web vulnerability scanning tool that analyzes websites for common security misconfigurations. The scanner performs passive security checks such as HTTP security header analysis, SSL certificate validation, open port detection, and CMS identification. The system generates a structured security report and allows exporting the results as a downloadable PDF. The tool helps website owners quickly identify potential security weaknesses and improve their website security.

Steps to Run:

Install Python on your system.

Install required packages:

pip install fastapi uvicorn requests beautifulsoup4 reportlab

Start the application:

uvicorn api.app:app --reload

Open your browser and go to:

http://127.0.0.1:8000/docs

Enter a website URL and execute the scan to view the vulnerability analysis.

Note:
This tool performs passive security analysis only. Scan only websites that you own or have permission to test.
