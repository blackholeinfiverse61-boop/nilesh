from metrics_service import metrics_service

# Test the metrics summary
print("Testing metrics summary...")
summary = metrics_service.get_metrics_summary()
print("Summary:", summary)

print("\nTesting recent calls...")
recent = metrics_service.get_recent_calls(5)
print("Recent calls:", recent)