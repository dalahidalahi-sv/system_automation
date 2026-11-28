# System Automation

## Overview

This project is a Python 
command-line application for automating 
file management tasks.

It helps users organize files,
create backups, convert CSV data into JSON
, and generate reports about completed 
operations.

## Features

- Organize files by type.
- Create backups of files.
- Convert CSV files into JSON.
- Generate reports about completed operations.

## Technologies 

- Python 3.10.14
- shutil 
- pathlib
- argparse 
- csv 
- json
- logging 
- datetime 
- Git

## Project Structure

```text
system_automation/
│
├── backup_files/
│   └── backup.py
│
├── config/
│   └── logging_config.py
│
├── convert_files/
│   └── convert.py
│
├── create_files_testings/
│   └── create_files.py
│
├── file_storage/
│   └── storage_json.py
│
├── organizer_files/
│   └── organizer.py
│
├── report_files/
│   └── report.py
│
├── .gitignore
├── main.py
└── README.md
```

## Requirements

Make sure you have Python installed

## Installation

git clone https://github.com/dalahidalahi-sv/system_automation.git

cd system_automation

## Usage

Display available commands:

```bash
python main.py --help
```

Organize files:

```bash
python main.py organizer --source folder_files 
--destination file_destination
```
Create backups:

```bash
python main.py backup --source folder_files 
--destination file_destination
```

Convert CSV files into JSON:

```bash
python main.py convert --source folder_files 
--destination file_destination
```

Display the operation report:

```bash
python main.py report --json PATH_TO_REPORT.json
```