import requests
import json

# Test the metrics API endpoint
try:
    response = requests.get("http://localhost:8001/api/metrics")
    if response.status_code == 200:
        data = response.json()
        print("API /api/metrics endpoint is working!")
        print(f"Total calls: {data['api_metrics']['total_calls']}")
        print(f"Average latency: {data['avg_latency_ms']} ms")
        print(f"Error rate: {data['error_rate']}")
        print(f"Total responses: {data['total_responses']}")
    else:
        print(f"API returned status code: {response.status_code}")
        print(response.text)
except Exception as e:
    print(f"Error calling API: {e}")
    print("The API server might not be running. Please start it with: python api_nilesh.py")