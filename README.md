SkillMe Internship - Week 1

Task 1 : System Health Snapshot(Computer Health Monitor)

A Python-based system monitoring tool that generates a quick computer health report.

Features

- Displays total, used, and free disk space.
- Calculate folder size.
- Counts the number of files.
- Identifies the top 5 largest files.
- Saves a summary in "health_log.txt".

Technologies Used

- Python
- OS Module
- Shutil Module
- Heapq Module
- Datetime Module

How to Run

1. Install Python.
2. Open the project folder in VS Code.
3. Run the following command:

python monitor.py

4. Enter the folder path or press Enter to scan the current folder.

Internship Details

Platform: SkillMe Internship
Week: 1
Task: Task 1 – System Health Snapshot
Language: Python

---

Completed as part of my Python Programming Internship at SkillMe.


SkillMe Internship – Week 2

Task 2 : Configurable Checks with Classes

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

Project Structure

Week_2/
│
├── checks.py
├── config.py
├── main.py
├── config.json
├── history.json
└── README.md

Concepts Covered

- Object-Oriented Programming (OOP)
- Classes and Inheritance
- Functions and Methods
- JSON File Handling
- Exception Handling
- Directory Traversal
- File Operations
- Data Processing

How to Run

1. Clone or download the repository.
2. Open the project folder in VS Code.
3. Configure the required thresholds and folders in "config.json".
4. Run the program:

python main.py

5. View the monitoring results in the terminal.
6. Use the summary option to view previous check failure counts.

Internship Details

Platform: SkillMe Internship
Week: 2
Task: Task 2 – Configurable Checks with Classes
Language: Python

---

Completed as part of my Python Programming Internship at SkillMe.
