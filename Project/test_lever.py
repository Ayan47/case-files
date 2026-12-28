from lever_fetcher import normalize

def test_normalize():
        job = {
        "id": "abc123",
        "text": "Engineer",
        "categories": {"location": "Bengaluru"},
        }
        result = normalize(job, "palantir")
        assert result["title"] == "Engineer"
        assert result["location"] == "Bengaluru"
        assert result["company"] == "palantir"
        
def test_missing_location():
    job = {"id": "xyz789", "text": "Analyst"}
    result = normalize(job, "paytm")
    assert result["location"] is None
