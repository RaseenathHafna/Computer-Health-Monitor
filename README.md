SkillMe Internship – Python Programming Projects

Week 1 – Computer Health Monitor

Task 1: Computer Health Monitoring System

Project Overview

This project focuses on developing a Python-based Computer Health Monitor that generates a quick and detailed report of computer storage and file system information. The application analyses disk usage, calculates folder sizes, counts files, and identifies the largest files within a selected directory.

Features

- Disk Space Monitoring: Displays total, used, and free disk space.
- Folder Size Calculation: Calculates the overall size of selected directories.
- File Counting: Counts the total number of files within a specified folder.
- Largest File Analysis: Identifies the top five largest files in a directory.
- Health Report Generation: Saves monitoring summaries in "health_log.txt".
- Directory Scanning: Allows users to enter a folder path or scan the current working directory.

Technologies Used

- Python
- OS Module
- Shutil Module
- Heapq Module
- Datetime Module

Concepts Covered

- Python Fundamentals
- Functions and Methods
- File Handling
- Directory Traversal
- Disk Space Management
- File Size Calculation
- Data Processing
- Exception Handling

How to Run

1. Install Python on your system.
2. Open the project folder in VS Code.
3. Run the following command:

python monitor.py

4. Enter the folder path or press Enter to scan the current folder.
5. View the computer health report in the terminal.
6. Check "health_log.txt" for the saved monitoring summary.

Internship Details

Platform: SkillMe Internship
Week: 1
Task: Task 1 – Computer Health Monitor
Language: Python

---

Completed as part of my Python Programming Internship at SkillMe.

Week 2 – Configurable Checks with Classes

Task 2: Configurable Computer Health Monitoring System

Project Overview

This project focuses on building a configurable computer monitoring tool using Python classes. It extends the Week 1 Computer Health Monitor by introducing a class-based structure and JSON configuration to make system checks more flexible and organised.

Features

- Disk Space Check: Monitors total, used, and free disk space.
- Folder Size Check: Calculates the size of selected directories.
- Large File Check: Identifies the five largest files in a folder.
- Configurable Settings: Uses "config.json" to manage thresholds and folders.
- Status Monitoring: Displays colour-coded OK, WARN, and FAIL results in the terminal.
- History Tracking: Saves results from multiple runs in "history.json", keeping only the latest 50 runs.
- Failure Summary: Provides a summary of how many times each check has failed.

Technologies Used

- Python
- JSON
- OS Module
- Shutil Module
- Heapq Module
- Datetime Module
- ANSI Colour Codes

Concepts Covered

- Object-Oriented Programming (OOP)
- Classes and Inheritance
- Functions and Methods
- JSON File Handling
- Exception Handling
- Directory Traversal
- File Operations
- Data Processing
- Configurable Monitoring
- Historical Data Management

How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Configure the required thresholds and folders in "config.json".
4. Run the program:

python main.py

5. View the monitoring results in the terminal.
6. Use the summary option to view previous check failure counts.
7. Check "history.json" for previously recorded monitoring results.

Internship Details

Platform: SkillMe Internship
Week: 2
Task: Task 2 – Configurable Checks with Classes
Language: Python

---

Completed as part of my Python Programming Internship at SkillMe.

Week 3 – Website Uptime Monitor

Task 3: Website Uptime Monitoring System

Project Overview

This project focuses on extending Python's capabilities into network monitoring through HTTP-based website surveillance, connectivity assessment, and response-performance evaluation.

Developed a Python-driven Website Uptime Monitor designed to systematically examine website accessibility, measure server responsiveness, and document connectivity irregularities through automated HTTP interactions.

Features

- Website Reachability Assessment: Performs systematic availability checks across multiple website endpoints, distinguishing accessible destinations from unreachable hosts.
- HTTP Response Classification: Evaluates HTTP status codes to interpret server responses and identify successful connections, unexpected responses, and request failures.
- Latency and Response-Time Analytics: Captures response durations to assess server responsiveness and identify potential performance inconsistencies.
- Exception and Connectivity Management: Implements structured exception handling to manage request timeouts, connection interruptions, and network-related anomalies with descriptive error reporting.
- Structured Monitoring Archives: Maintains chronological records of website URLs, execution timestamps, HTTP status codes, response durations, and monitoring outcomes in "uptime.csv".
- Uptime Metrics and Performance Evaluation: Computes individual website availability percentages and average response durations, providing a consolidated perspective on connectivity reliability.

Technologies Used

- Python
- Requests Library
- CSV Module
- JSON Module
- Time Module

Concepts Covered

- HTTP Protocol Interaction
- Website Availability Monitoring
- HTTP Status Code Interpretation
- Response-Time Measurement
- Network Request Handling
- Exception Handling
- Configuration-Driven Execution
- CSV File Handling
- Data Persistence
- Uptime Percentage Calculation
- Performance Analysis

How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Configure the website URLs and monitoring settings in "config.json".
4. Install the required dependencies:

pip install -r requirements.txt

5. Run the monitoring program:

python main.py

6. View the website availability and response-time results in the terminal.
7. Check "uptime.csv" for recorded website monitoring history.
8. Review the uptime reports and performance statistics.

Internship Details

Platform: SkillMe Internship
Week: 3
Task: Task 3 – Website Uptime Monitor
Language: Python

---

Completed as part of my Python Programming Internship at SkillMe.

Week 4 – Scheduled Monitoring, Alerts and Tests

Task 4: Scheduled Monitoring, Alerts and Automated Testing

Project Overview

This project focuses on extending the Website Uptime Monitor with scheduled monitoring, automatic alert notifications, HTML status page generation, and automated testing using Python.

It builds upon the Week 3 Website Uptime Monitor by introducing continuous monitoring through watch mode, consecutive failure tracking, recovery notifications, and unit testing to make the monitoring system more reliable, automated, and efficient.

Features

- Scheduled Monitoring: Runs health checks automatically at regular intervals using watch mode.
- Consecutive Failure Tracking: Tracks repeated failures for each check and triggers alerts only after two consecutive failures.
- Alert Notifications: Displays alert messages in the terminal and saves them in "alerts.log".
- Recovery Notifications: Displays a RECOVERED message when a previously failing check returns to normal.
- HTML Status Page: Automatically generates "status.html" with monitoring results, colour-coded statuses, and last-checked timestamps.
- Automatic Page Refresh: Refreshes the HTML status page automatically to display updated monitoring results.
- Uptime Monitoring: Continues tracking website availability and response times.
- Automated Testing: Uses pytest to test monitoring logic, alert counters, uptime calculations, and website failure handling.
- Mock Network Testing: Uses "unittest.mock.patch" to simulate network failures without making real internet requests.
- Graceful Shutdown: Handles KeyboardInterrupt to stop scheduled monitoring cleanly using Ctrl+C.

Technologies Used

- Python
- Requests Library
- Pytest
- Unittest Mock
- HTML
- CSS
- JSON
- CSV
- Time Module
- OS Module

Concepts Covered

- Scheduled Task Execution
- Continuous Monitoring
- Loops and Time Intervals
- Failure Tracking and Alert Logic
- Consecutive Failure Detection
- Recovery Detection
- File Handling and Logging
- HTML Page Generation
- Website Uptime Monitoring
- Unit Testing with Pytest
- Mocking Network Requests
- Exception Handling
- Automated Monitoring and Reporting
- Graceful Program Termination

How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Configure the required monitoring settings and website URLs in "config.json".
4. Install the required dependencies:

pip install -r requirements.txt

5. Run the monitoring program:

python main.py

6. Start scheduled monitoring mode:

python main.py watch --every 60

7. Open "status.html" in a web browser to view the monitoring dashboard.
8. Check "alerts.log" for alert and recovery messages.
9. Run the automated tests:

python -m pytest -v

10. Stop watch mode using Ctrl+C.

Internship Details

Platform: SkillMe Internship
Week: 4
Task: Task 4 – Scheduled Monitoring, Alerts and Tests
Language: Python

---

Completed as part of my Python Programming Internship at SkillMe.
