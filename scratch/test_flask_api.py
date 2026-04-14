import requests

def test_api():
    base_url = "http://localhost:5001"
    
    # Test Root
    print("Testing Root...")
    try:
        r = requests.get(base_url)
        print(f"Root status: {r.status_code}")
    except Exception as e:
        print(f"Root failed: {e}")

    # Test Summarize
    print("\nTesting /api/summarize...")
    try:
        r = requests.post(f"{base_url}/api/summarize", json={"text": "This is a test text for summarization."})
        print(f"Summarize status: {r.status_code}")
        print(f"Summarize result: {r.json()}")
    except Exception as e:
        print(f"Summarize failed: {e}")

if __name__ == "__main__":
    test_api()
