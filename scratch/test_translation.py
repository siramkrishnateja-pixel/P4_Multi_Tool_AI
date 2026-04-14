import requests

def test_translation():
    base_url = "http://localhost:5001"
    
    print("Testing /api/translate...")
    try:
        r = requests.post(f"{base_url}/api/translate", json={
            "text": "Hello, how are you today?",
            "target_lang": "French"
        })
        print(f"Status: {r.status_code}")
        print(f"Result: {r.json()}")
    except Exception as e:
        print(f"Translation failed: {e}")

if __name__ == "__main__":
    test_translation()
