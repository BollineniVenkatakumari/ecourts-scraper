# eCourts Scraper

## Overview
This project is a Python script named **`ecourts_scraper.py`** that simulates fetching court listings from the Indian eCourts portal.  
It helps users:  

- Enter case details (CNR number or Case Type, Number, Year)  
- Check if the case is listed **today or tomorrow**  
- Display **serial number** and **court name** if listed  
- Optionally **download a PDF** (simulated)    

This project is built using **only Python standard libraries**, so no extra installations are required.


## Setup Instructions

## Install Python
Make sure **Python 3** is installed on your system.  
Check in terminal/command prompt:
python --version

## How to Run the Script
- Open your folder in VS Code.
- Open the Terminal inside VS Code (Terminal → New Terminal).
- Run the script:
- python ecourts_scraper.py
- Follow the on-screen prompts, for example:
  Enter CNR number: 1234567890123456
  Check for (today/tomorrow): today
  Do you want to download PDF if available? (yes/no): yes


## Example output
Searching for CNR 1234567890123456 for date: 20-10-2025
Case(s) found:
Serial Number: 101 | Court Name: Court A
PDF downloaded: pdfs/case101.pdf

Results saved to: output/results_20-10-2025.json


## Author
Bollineni Venkatakumari
Intern - Python Developer
Email: kumaribollineni99@gmail.com

## Note
This project is a simulation for internship practice.
It does not fetch live data from eCourts but demonstrates Python programming, file handling, and project submission workflow.