import requests
from bs4 import BeautifulSoup
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def detect_cms(url):

    result = {
        "cms_detected": None
    }

    try:

        response = requests.get(url, verify=False, timeout=10)

        soup = BeautifulSoup(response.text, "html.parser")

        meta_tags = soup.find_all("meta")

        for tag in meta_tags:

            if tag.get("name") == "generator":

                content = tag.get("content", "").lower()

                if "wordpress" in content:
                    result["cms_detected"] = "WordPress"

                elif "drupal" in content:
                    result["cms_detected"] = "Drupal"

                elif "joomla" in content:
                    result["cms_detected"] = "Joomla"

        return result

    except Exception as e:

        return {"error": str(e)}