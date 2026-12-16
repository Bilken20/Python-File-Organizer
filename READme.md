# Python File Organizer 📁

A simple Python automation tool that organizes files into categorized folders based on their file extensions. It also maintains an activity log recording every successful file movement, including timestamps and file paths.

## Features

- **Automatic File Sorting:** Organizes files based on their extensions.
- **Category Management:** Sorts files into predefined categories.
- **Automatic Folder Creation:** Creates destination folders if they don't exist.
- **Activity Logging:** Records every successful file movement in `sort_log.txt`.
- **Timestamp Tracking:** Records the date and time of each file movement.
- **Directory Protection:** Skips existing folders to avoid processing them as files.

## File Categories

| Category | File Extensions |
|---|---|
| Contracts | `.docx`, `.doc` |
| Evidence | `.jpg`, `.jpeg`, `.png` |
| Filings | `.pdf` |
| Correspondence | `.txt`, `.eml` |
| Other | All other file types |

## Technologies Used

- Python 3
- OS module
- Shutil module
- Datetime module

**Dependencies:** No external Python packages required. All modules used are part of Python's standard library.


## Installation

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Navigate into the project directory:

```bash
cd File-Organizer
```

3. Run the script:

```bash
python file_organizer.py
```

## Configuration

Before running the script, update the `SOURCE` variable in `file_organizer.py` to point to the directory you want to organize.

Example:

```python
SOURCE = "C:/Users/LawFirm/Documents"
```

You can also modify the `CATEGORIES` dictionary to add or remove file categories and extensions.

## Activity Logging

The script automatically records file movements in `sort_log.txt`.

Each log entry contains:

- Date and time of movement.
- Original file path.
- Destination file path.

Example:

```text
2026-12-16 15:30:12 | Documents/contract.docx -> Documents/Contracts/contract.docx
```

Previous log entries are preserved whenever the script runs again.

