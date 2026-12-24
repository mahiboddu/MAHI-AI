
import re
from collections import defaultdict
from pathlib import Path


def analyse_login_logs():
    log_file = Path(__file__).parent / "login.log"

    if not log_file.exists():
        return {"error": "login.log file not found."}

    results = defaultdict(lambda: {
        "failed_attempts": 0,
        "successful_attempts": 0
    })

    pattern = re.compile(
        r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} "
        r"(FAILED_LOGIN|SUCCESS_LOGIN) IP="
        r"(\d{1,3}(?:\.\d{1,3}){3})$"
    )

    with log_file.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            match = pattern.fullmatch(line)

            if not match:
                continue

            event, ip = match.groups()

            # Validate IP address
            octets = ip.split(".")
            if not all(0 <= int(part) <= 255 for part in octets):
                continue

            if event == "FAILED_LOGIN":
                results[ip]["failed_attempts"] += 1
            elif event == "SUCCESS_LOGIN":
                results[ip]["successful_attempts"] += 1

    findings = []

    for ip, data in results.items():
        failed = data["failed_attempts"]
        successful = data["successful_attempts"]

        if failed >= 5 and successful > 0:
            severity = "CRITICAL"
            reason = "Repeated failed logins followed by a successful login."
        elif failed >= 5:
            severity = "HIGH"
            reason = "High number of failed login attempts."
        else:
            severity = "LOW"
            reason = "Failed login threshold not reached."

        findings.append({
            "ip": ip,
            "failed_attempts": failed,
            "successful_attempts": successful,
            "severity": severity,
            "reason": reason
        })

    return findings


if __name__ == "__main__":
    for result in analyse_login_logs():
        print(result)
