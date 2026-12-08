# Automated Security Log Analyzer

## Author
Raymart Bobadilla
National University
CYB333: Security Automation

## Project Overview

The Automated Security Log Analyzer is a Python-based
security automation tool designed to analyze simulated
authentication logs and identify potentially suspicious
login activity.

The program automatically counts failed login attempts
from each IP address and generates an alert when an IP
address reaches three or more failed login attempts.

## Project Objectives

- Automate security log analysis.
- Identify repeated failed login attempts.
- Detect potentially suspicious IP addresses.
- Reduce manual log analysis.
- Generate an automated security report.
- Demonstrate Python's role in defensive cybersecurity.

## Features

- Reads and analyzes security log files.
- Counts successful and failed login attempts.
- Tracks failed login attempts by IP address.
- Generates alerts for suspicious activity.
- Displays a security summary.
- Automatically generates a text-based security report.
- Handles missing input files without crashing.

## Requirements

- Python 3
- Visual Studio Code or another text editor
- Windows, Linux, or macOS

No external Python libraries or API keys are required.

## Project Files

- security_analyzer.py: Main Python program.
- security_log.txt: Simulated authentication logs.
- security_report.txt: Automatically generated report.
- Screenshots: Evidence of program execution and testing.

## Setup and Usage

1. Download or clone this repository.
2. Open the project folder in Visual Studio Code.
3. Open a terminal in the project directory.
4. Run the following command:

    python security_analyzer.py

5. Review the results displayed in the terminal.
6. Open security_report.txt to view the generated report.

## Testing Results

The program was tested using simulated authentication
logs containing successful and failed login attempts.

Final test results:

- Total events: 11
- Successful logins: 2
- Failed logins: 9
- Suspicious IP addresses: 3

The program was also tested with a missing log file to
verify that it handles errors without crashing.

## Limitations

The program uses simulated logs and a fixed detection
threshold of three failed login attempts. It does not
perform real-time monitoring or confirm that an IP
address is malicious.

## Future Improvements

- Real-time security log monitoring.
- Configurable alert thresholds.
- Timestamp-based detection.
- Integration with SIEM platforms.
- Automated email notifications.
- Support for additional log formats.

## AI Assistance

ChatGPT was used to assist with project planning,
Python code development, debugging, testing, and
documentation. The program was executed and tested
locally to verify its functionality.

## Disclaimer

This project was developed for educational purposes
to demonstrate defensive cybersecurity automation.
