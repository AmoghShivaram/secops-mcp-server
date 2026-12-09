IOC_DB = {"192.0.2.1": "C2_BOTNET", "evil.example.com": "PHISHING"}

def lookup_ioc(indicator: str) -> dict:
    verdict = IOC_DB.get(indicator.strip(), "CLEAN")
    return {"indicator": indicator, "verdict": verdict, "malicious": verdict != "CLEAN"}
