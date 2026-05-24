# Dataset Manager

A robust, object-oriented Python CLI tool designed for loading, validating, and cleaning raw dataset files. 

## 🚀 Overview
This project was built to practice core Python engineering principles, specifically focusing on building reliable data pipelines before feeding data into downstream analytical models. 

## 🛠️ Core Concepts Demonstrated
* **Object-Oriented Programming (OOP):** Encapsulates data state and processing logic within a unified `Dataset` class, utilizing constructors (`__init__`) to manage internal attributes.
* **Safe File Handling:** Utilizes Python context managers (`with open`) to ensure memory-safe file reading and automatic resource cleanup.
* **Domain-Specific Error Handling:** Implements custom exception classes (e.g., `DataNotLoadedError`) and robust `try-except` blocks to prevent premature data processing and ensure pipeline integrity.
* **Data Sanitization:** Strips hidden formatting characters (`\n`) and parses comma-separated strings into properly structured, iterable Python lists.

## 💻 Usage

1. Ensure your raw data is saved in standard plain-text CSV format.
2. Instantiate the `Dataset` class with your file path.
3. Run the script:
   ```bash
   python dataset.py