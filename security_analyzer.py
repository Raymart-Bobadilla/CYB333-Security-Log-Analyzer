# CYB333 Final Project
# Raymart Bobadilla
# Security Log Analyzer

def analyze_logs():
    failed_attempts = {}
    total_events = 0
    successful_logins = 0
    failed_logins = 0
    suspicious_ips = 0

    # Read the security log file
    try:
        with open("security_log.txt", "r") as file:
            for line in file:
                parts = line.strip().split()

                if len(parts) != 4:
                    continue

                total_events += 1
                event = parts[2]
                ip_address = parts[3]

                if event == "FAILED_LOGIN":
                    failed_logins += 1
                    failed_attempts[ip_address] = (
                        failed_attempts.get(ip_address, 0) + 1
                    )

                elif event == "SUCCESS_LOGIN":
                    successful_logins += 1

    except FileNotFoundError:
        print("Error: Security log file not found.")
        return

    # Create the security report
    report = []
    report.append("=== Security Log Analysis ===")

    for ip, count in failed_attempts.items():
        report.append(f"IP Address: {ip}")
        report.append(f"Failed Login Attempts: {count}")

        if count >= 3:
            report.append("ALERT: Suspicious activity detected!")
            suspicious_ips += 1

        report.append("---------------------------")

    # Create a summary of the results
    report.append("=== Security Summary ===")
    report.append(f"Total Events: {total_events}")
    report.append(f"Successful Logins: {successful_logins}")
    report.append(f"Failed Logins: {failed_logins}")
    report.append(f"Suspicious IP Addresses: {suspicious_ips}")

    # Display the report
    for line in report:
        print(line)

    # Save the report to a text file
    with open("security_report.txt", "w") as file:
        for line in report:
            file.write(line + "\n")

    print("\nSecurity report saved successfully.")


analyze_logs()
