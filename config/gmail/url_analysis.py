from dotenv import load_dotenv
import os
import requests
import re

load_dotenv()

# Search the email body for URLs
def get_urls(email_body):
    # Pattern used to get URLs from plaintext or from HTML tags
    pattern = (
        r'https?://(?:[-\w.]|(?:%[\da-fA-F]{2}))+'
        r'(?:/[^\s<>"\']*)?'
    )

    # Find all of the URLs in the body of the email
    urls = re.findall(pattern, email_body)
    # Used to hold all of the URLs and their results
    url_results = []

    # Add every URL and its scan result to the list
    for url in urls:
        url_scan = Google_scan(url)
        url_results.append(url_scan)

    # Get the malicious URLs from the URL list and scan them via VirusTotal
    malicious_urls = []
    for result in url_results:
        if result["status"] == "MALICIOUS":
            malicious_urls.append(result["url"])

    malicious_url_results = VirusTotal_scan(malicious_urls)

    return url_results, malicious_url_results

def get_auth_headers(headers):
    for header in headers:
        if header["name"].lower() == "authentication-results":
            auth_results = header["value"]

    if "spf=pass" in auth_results:
        spf = "Pass"
    elif "spf=fail" in auth_results:
        spf = "Fail"
    else:
        spf = "Unknown"

    if "dkim=pass" in auth_results:
        dkim = "Pass"
    elif "dkim=fail" in auth_results:
        dkim = "Fail"
    else:
        dkim = "Unknown"

    if "dmarc=pass" in auth_results:
        dmarc = "Pass"
    elif "dmarc=fail" in auth_results:
        dmarc = "Fail"
    else:
        dmarc = "Unknown"

    return {
        "spf: ": spf,
        "dkim: ": dkim,
        "dmarc: ": dmarc
    }

# Send the URL to Google Safe Browsing for scanning
def Google_scan(url):
    googleAPI = os.getenv("GOOGLE_SAFE_BROWSING_API_KEY")

    endpoint = (
        f"https://safebrowsing.googleapis.com/v4/threatMatches:find"
        f"?key={googleAPI}"
    )

    payload = {
        "client": {
            "clientId": "gmail-ai-phishing-detector",
            "clientVersion": "1.0"
        },
        "threatInfo": {
            "threatTypes": [
                "MALWARE",
                "SOCIAL_ENGINEERING",
                "UNWANTED_SOFTWARE"
            ],
            "platformTypes": [
                "ANY_PLATFORM"
            ],
            "threatEntryTypes": [
                "URL"
            ],
            "threatEntries": [
                {
                    "url": url
                }
            ]
        }
    }

    response = requests.post(
        endpoint,
        json=payload
    )

    data = response.json()

    # Return if the URL is safe
    if "matches" not in data:
        return {
            "url": url,
            "status": "SAFE",
            "threat_type": None
        }

    # Return if the URL is Malicious
    return {
        "url": url,
        "status": "MALICIOUS",
        "threat_type": data["matches"][0]["threatType"]
    }

# Send the URL to VirusTotal for scanning
def VirusTotal_scan(urls):
    data = {}

    for url in urls:
        headers = {
            "x-apikey": os.getenv("VIRUSTOTAL_API_KEY")
        }

        response = requests.post(
            "https://www.virustotal.com/api/v3/urls",
            headers=headers,
            data={
                "url": url
            }
        )

        analysis_id = response.json()["data"]["id"]

        response = requests.get(
            f"https://www.virustotal.com/api/v3/analyses/{analysis_id}",
            headers=headers
        )

        stats = response.json()["data"]["attributes"]["stats"]

        malicious = stats["malicious"]
        suspicious = stats["suspicious"]
        harmless = stats["harmless"]

        data[url] = [f"Malicious: {malicious}, Suspicious: {suspicious}, Harmless: {harmless}"]

    return data