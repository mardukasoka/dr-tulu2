"""Indigo local-only evidence retrieval; no terminal or model execution."""
import json
from urllib.request import Request, build_opener, HTTPHandler, HTTPRedirectHandler, ProxyHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("Redirects disabled")

def retrieve(question: str, limit: int = 3, timeout: int = 20):
    if not isinstance(question, str) or not question.strip() or len(question) > 2000:
        raise ValueError("Invalid question")
    if type(limit) is not int or not 1 <= limit <= 10:
        raise ValueError("Invalid limit")
    if not 1 <= timeout <= 30:
        raise ValueError("Invalid timeout")
    request = Request("http://127.0.0.1:1214/search",
        data=json.dumps({"mode":"query","query":question,"num_results":limit}).encode(),
        headers={"Content-Type":"application/json"})
    opener = build_opener(ProxyHandler({}), HTTPHandler(), NoRedirect())
    with opener.open(request, timeout=timeout) as response:
        raw = response.read(1_000_001)
    if len(raw) > 1_000_000:
        raise ValueError("Response too large")
    return {"question":question,"status":"unverified","backend":"dr-tulu2-local",
            "evidence":json.loads(raw)}
