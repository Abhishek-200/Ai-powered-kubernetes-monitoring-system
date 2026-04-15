import requests
import time

SERVICES = {
    "auth": "http://localhost:30001/health",
    "product": "http://localhost:30002/products",
    "order": "http://localhost:30003/orders"
}

# Simulated logs (later we can fetch real logs)
LOGS = {
    "auth": "User login successful",
    "product": "Database connection slow",
    "order": "Error: payment failed"
}

def check_services():
    results = {}
    
    for name, url in SERVICES.items():
        try:
            res = requests.get(url, timeout=2)
            results[name] = "OK" if res.status_code == 200 else "ERROR"
        except:
            results[name] = "DOWN"
    
    return results

def analyze_logs():
    insights = {}
    
    for service, log in LOGS.items():
        if "error" in log.lower():
            insights[service] = " Critical issue detected"
        elif "slow" in log.lower():
            insights[service] = " Performance issue"
        else:
            insights[service] = " Normal"
    
    return insights

def ai_analysis(status, logs):
    print("\n AI Insights:")
    
    for service in status:
        print(f"\n🔹 {service.upper()}")
        print(f"Status: {status[service]}")
        print(f"Log Analysis: {logs[service]}")

while True:
    print("\n==============================")
    print(" Monitoring + AI Log Analysis")

    status = check_services()
    logs = analyze_logs()
    
    ai_analysis(status, logs)
    
    time.sleep(10)
