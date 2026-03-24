# ================================
# Log Analyzer
# DevOps Python Project 3
# ================================
import os
import random
from datetime import datetime, timedelta


# ---- Function 1: log() ----
def log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{timestamp}] {message}"
    print(log_message)
    with open("analyzer.log", "a") as file:
        file.write(log_message + "\n")


# ---- Function 2: create_sample_logs() ----
def create_sample_logs():
    os.makedirs("logs", exist_ok=True)

    log_files = ["web-01.log", "web-02.log", "db-01.log", "app-01.log"]
    log_levels = ["INFO", "WARNING", "ERROR"]

    # ✅ named 'messages' not 'message'
    messages = {
        "INFO": ["Server started", "Health check passed", "Request processed"],
        "WARNING": ["High CPU usage", "Memory usage high"],
        "ERROR": ["Connection failed", "Disk full", "Timeout error"]
    }

    base_time = datetime.now()

    for filename in log_files:
        file_path = os.path.join("logs", filename)

        with open(file_path, "w") as f:
            for i in range(10):
                time = base_time + timedelta(seconds=i)
                level = random.choice(log_levels)
                msg = random.choice(messages[level])  # ✅ msg not message
                server = filename.replace(".log", "")
                log_line = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {level} {server} {msg}\n"
                f.write(log_line)

    log("Sample log files created in logs/ folder")  # ✅ inside function!


# ---- Function 3: analyze_file() ----
def analyze_file(filepath):
    errors = []
    warnings = []

    with open(filepath, "r") as file:
        for line in file:
            line = line.strip()
            if "ERROR" in line:
                errors.append(line)
            elif "WARNING" in line:
                warnings.append(line)

    filename = os.path.basename(filepath)

    return {
        "filename": filename,
        "errors": errors,        # ✅ fixed typo
        "warnings": warnings,
        "error_count": len(errors),
        "warning_count": len(warnings)
    }


# ---- Function 4: analyze_all_logs() ----
def analyze_all_logs(logs_folder):
    results = []
    files = os.listdir(logs_folder)

    for filename in files:
        if filename.endswith(".log"):
            filepath = os.path.join(logs_folder, filename)
            result = analyze_file(filepath)
            log(f"{filename} → Errors: {result['error_count']} | Warnings: {result['warning_count']}")
            results.append(result)

    return results


# ---- Function 5: write_report() ----
def write_report(results):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_file = "summary_report.txt"

    total_errors = 0
    total_warnings = 0

    with open(report_file, "w") as f:
        f.write("============================\n")
        f.write("LOG ANALYSIS REPORT\n")
        f.write(f"{timestamp}\n")
        f.write("============================\n")

        for result in results:
            f.write(f"\nFile     : {result['filename']}\n")
            f.write(f"Errors   : {result['error_count']}\n")
            f.write(f"Warnings : {result['warning_count']}\n")

            total_errors += result["error_count"]
            total_warnings += result["warning_count"]

        # Summary
        f.write("\n============================\n")
        f.write(f"Total Files    : {len(results)}\n")
        f.write(f"Total Errors   : {total_errors}\n")
        f.write(f"Total Warnings : {total_warnings}\n")

        # Most problematic server
        most_problematic = max(results, key=lambda x: x["error_count"])
        f.write("\n============================\n")
        f.write(f"MOST PROBLEMATIC: {most_problematic['filename']}\n")
        f.write(f"Errors: {most_problematic['error_count']} | ")
        f.write(f"Warnings: {most_problematic['warning_count']}\n")
        f.write("============================\n")

    log(f"Report written to {report_file}")


# ---- main() ----
def main():
    log("Starting Log Analyzer...")
    create_sample_logs()
    results = analyze_all_logs("logs")
    write_report(results)
    log("Analysis complete!")


if __name__ == "__main__":
    main()