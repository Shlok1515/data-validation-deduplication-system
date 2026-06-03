# Data Validation and Deduplication System

## Project Overview

This project is designed to improve data quality by validating incoming records, detecting duplicate entries, and storing only unique and verified data in a database.

The system ensures database accuracy and efficiency by preventing redundant or invalid data from being stored.

## Features

* Validate incoming customer data
* Detect invalid email addresses
* Identify duplicate records
* Remove redundant entries
* Store clean records in a database
* Generate processing logs
* Produce data quality reports

## Project Workflow

CSV Input
→ Data Validation
→ Duplicate Detection
→ Data Cleaning
→ Database Storage
→ Logging
→ Reporting

## Technologies Used

* Python
* Pandas
* SQLite
* Regular Expressions (Regex)
* Git
* GitHub

## Project Structure

Data-Deduplication-System

├── data/
│   └── customer.csv

├── scripts/
│   ├── validation.py
│   ├── deduplication.py
│   ├── upload.py
│   ├── view_db.py
│   └── report.py

├── database/

├── logs/

├── requirements.txt

└── README.md

## How to Run

1. Clone the repository

git clone <repository-url>

2. Install dependencies

pip install -r requirements.txt

3. Run validation

python scripts/validation.py

4. Run deduplication

python scripts/deduplication.py

5. Upload clean data

python scripts/upload.py

6. View stored data

python scripts/view_db.py

## Sample Results

* Total Records Processed: 4
* Invalid Records Found: 1
* Duplicate Records Found: 1
* Clean Records Stored: 2

## Future Enhancements

* AWS S3 Integration
* AWS RDS Database Integration
* Automated ETL Pipeline
* Real-time Data Validation
* Dashboard for Data Quality Monitoring

## Author

Shlok Singh
