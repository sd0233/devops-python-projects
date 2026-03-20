# ================================
# Server Health Monitor
# DevOps Python Project 1
# Author: Sahil
# ================================
import os
from datetime import datetime


# ---- Servers List ----
servers = [
    {"name": "web-01",   "ip": "192.168.1.10", "cpu": 45.0, "status": "up"},
    {"name": "web-02",   "ip": "192.168.1.11", "cpu": 78.0, "status": "up"},
    {"name": "db-01",    "ip": "192.168.1.12", "cpu": 92.0, "status": "up"},
    {"name": "cache-01", "ip": "192.168.1.13", "cpu": 55.0, "status": "down"},
    {"name": "app-01",   "ip": "192.168.1.14", "cpu": 88.0, "status": "up"},
]


# ---- Function 1: log() ----
def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}"
    print(log_message)
    with open("monitor.log", "a") as file:
        file.write(log_message + "\n")


# ---- Function 2: check_server() ----
def check_server(server):
    name = server.get("name", "unknown")
    cpu = server.get("cpu", 0)
    memory = server.get("memory", 0)
    status = server.get("status", "unknown")

    if status == "down":
        return f"ALERT: {name} is DOWN!"

    if cpu > 90:
        return f"CRITICAL: {name} CPU at {cpu}%"

    if cpu > 75:
        return f"WARNING: {name} CPU at {cpu}%"

    return f"OK: {name} is healthy"


# ---- Function 3: write_report() ----
def write_report(results):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    summary = {
        "OK": 0,
        "WARNING": 0,
        "CRITICAL": 0,
        "ALERT": 0,
    }

    with open("health_report.txt", "w") as file:
        # Header
        file.write("============================\n")
        file.write("SERVER HEALTH REPORT\n")
        file.write(f"{timestamp}\n")
        file.write("============================\n")

        # Each server
        for server in results:
            name = server.get("name", "unknown")
            ip = server.get("ip", "unknown")
            cpu = server.get("cpu", 0)
            result = server.get("result", "unknown")
            
            file.write(f"{name} | {ip} | CPU:{cpu}% | {result}\n")

            # Count summary
            if result.startswith("OK"):
                summary["OK"] += 1
            elif result.startswith("WARNING"):
                summary["WARNING"] += 1
            elif result.startswith("CRITICAL"):
                summary["CRITICAL"] += 1
            elif result.startswith("ALERT"):
                summary["ALERT"] += 1



        # Summary
        file.write("============================\n")
        file.write(f"Total Servers : {len(results)}\n")
        file.write(f"OK            : {summary['OK']}\n")
        file.write(f"Warning       : {summary['WARNING']}\n")
        file.write(f"Critical      : {summary['CRITICAL']}\n")
        file.write(f"Alert (Down)  : {summary['ALERT']}\n")
        file.write("============================\n")

    print("Report written to health_report.txt")


# ---- Function 4: main() ----
def main():
    log("Starting Server Health Monitor...")

    results = []

    for server in servers:
        result = check_server(server)
        log(result)
        
        
        results.append({
            "name": server["name"],
            "ip": server["ip"],
            "cpu": server["cpu"],
            "status": server["status"],
            "result": result  
        })

    write_report(results)

    log("Monitor complete!")


# ---- Entry Point ----
if __name__ == "__main__":
    main()