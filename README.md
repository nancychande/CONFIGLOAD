# CONFIGLOAD – Configuration Loader with Fallback Defaults

## Case Study No. 98

### Project Description
CONFIGLOAD is a Python-based configuration loader that reads application settings from a text file. It checks the values and uses default settings whenever a value is missing or invalid.

### Objectives
- Read configuration settings from a text file.
- Validate port and timeout values.
- Handle missing configuration files.
- Ignore unknown settings.
- Use default values when required.
- Handle errors using exception handling.

### Technologies Used
- Python 3
- Visual Studio Code
- Text file handling

### Default Settings

| Setting | Default Value |
|---|---|
| Port | 8080 |
| Theme | light |
| Language | en |
| Timeout | 30 |

### Python Concepts Used
1. Variables and dictionaries
2. Functions
3. File handling
4. Conditional statements
5. Type conversion
6. try-except-else-finally
7. Exception handling

### How to Run
1. Download or clone the repository.
2. Open the project folder in VS Code.
3. Make sure Python is installed.
4. Run the command:

`python3 main.py`

### Testing
The project was tested with:
- Valid configuration file
- Missing configuration file
- Invalid port value
- Unknown configuration key
- Minimum valid port
- Maximum valid port
- Invalid timeout

### Conclusion
This project demonstrates how Python can read configuration files, validate data and handle errors using default values. It also demonstrates the use of file handling and exception handling.