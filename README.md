# Log Analyzer

![Python Version](https://img.shields.io/badge/python-3.x-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A lightweight and efficient Python script designed to parse server log files and extract critical error information. It quickly identifies lines containing errors, prints them out for review, and provides a total count of all errors found.

## 🚀 Features

- **Error Detection**: Scans through log files to pinpoint lines containing `ERROR`.
- **Summary Report**: Outputs the specific error lines and the total number of errors detected.
- **Lightweight**: Pure Python implementation with no external dependencies required.
- **Easy to Use**: Simple command-line execution for quick diagnostics.

## 📁 File Structure

```text
.
├── log_analyzer.py    # Main script to analyze logs
└── server.log         # Sample log file containing dummy data
```

## 🛠️ Prerequisites

- Python 3.x installed on your system.

## 💻 Usage

1. Ensure both `log_analyzer.py` and `server.log` are in the same directory.
2. If you want to analyze a different log file, simply replace `server.log` or rename your target file to match.
3. Open a terminal or command prompt in the project directory.
4. Run the script using Python:

```bash
python log_analyzer.py
```

## 📊 Example Output

Given the provided sample `server.log`, the output will be:

```text
Found Error -> ERROR Database connection failed
Found Error -> ERROR Timeout while calling external service
Found Error -> ERROR Invalid credentials provided

Total Errors Found: 3
```

## 📝 Customization

Currently, the script is hardcoded to look for a file named `server.log`. You can easily adapt it by modifying the `open("server.log", "r")` line in `log_analyzer.py` to point to any other log file path or accept command-line arguments (e.g., using `sys.argv` or `argparse`).

## 📄 License

This project is open-source and available under the MIT License.
