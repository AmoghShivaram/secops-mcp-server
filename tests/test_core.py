from secops_mcp.evaluator import lookup_ioc

def test_malicious_ioc():
    assert lookup_ioc("192.0.2.1")["malicious"] is True

def test_clean_ioc():
    assert lookup_ioc("8.8.8.8")["malicious"] is False
