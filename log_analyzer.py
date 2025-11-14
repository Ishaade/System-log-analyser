import re
import csv
import argparse
from collections import defaultdict

PATTERNS = {
    "ERROR": re.compile(r"\berror\b", re.IGNORECASE),
    "WARNING": re.compile(r"\bwarn(ing)?\b", re.IGNORECASE),
    "FAILED_LOGIN": re.compile(r"Failed password for", re.IGNORECASE),
}

def analyze_log(file_path):
    results = defaultdict(list)
    with open(file_path, "r", errors="ignore") as logfile:
        for line_num, line in enumerate(logfile, start=1):
            for key, pattern in PATTERNS.items():
                if pattern.search(line):
                    results[key].append((line_num, line.strip()))
    return results

def save_report(results, output_file="log_report.csv"):
    with open(output_file, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Log Type", "Count", "Sample Lines"])
        for key, lines in results.items():
            sample = "; ".join([l for _, l in lines[:3]])
            writer.writerow([key, len(lines), sample])

def main():
    parser = argparse.ArgumentParser(description="System Log Analyzer Tool")
    parser.add_argument("--file", required=True, help="Path to log file (e.g. /var/log/syslog)")
    parser.add_argument("--output", default="log_report.csv", help="Output CSV report file")
    args = parser.parse_args()

    print(f"Analyzing log file: {args.file}...")
    results = analyze_log(args.file)

    print("Saving report...")
    save_report(results, args.output)

    print(f"✅ Report generated: {args.output}")

if __name__ == "__main__":
    main()
