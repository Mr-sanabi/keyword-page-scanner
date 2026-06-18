import requests

def fetch_page(url):
    try:
        response = requests.get(url, timeout=5)
        result = {
            "url": url,
            "status": "ok",
            "html": response.text,
            "error": "",
        }

        return result
    
    except requests.RequestException as error:  
        result = {
            "url": url,
            "status": "failed",
            "html": "",
            "error": str(error)
        }

        return result
    

def scan_keywords(html, keywords):
    matched_keywords = []
    for keyword in keywords:
        if keyword.lower() in html.lower():
            matched_keywords.append(keyword)
    
    return matched_keywords


def scan_page(url, keywords):
    fetch_result = fetch_page(url)
    if fetch_result["status"] == "failed":
        result = {
            "url": url,
            "status": "failed",
            "matched_keywords": "",
            "match_count": 0,
            "error": fetch_result["error"]
        }
        
        return result
    
    elif fetch_result["status"] == "ok":
        scan = scan_keywords(fetch_result["html"], keywords)
        result = {
            "url": url,
            "status": "ok",
            "matched_keywords": ";".join(scan),
            "match_count": len(scan),
            "error": ""
        }

        return result