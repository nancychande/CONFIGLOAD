# Configuration Loader Project
# Case Study No. 98

# Default settings of the application
default_config = {
    "port": 8080,
    "theme": "light",
    "language": "en",
    "timeout": 30
}

def load_config(filename):
    """Read settings from a file and check their values."""

    # Start with default settings
    config = default_config.copy()

    try:
        # Open the file and read its contents
        with open(filename, "r") as file:

            for line in file:
                line = line.strip()

                # Ignore blank lines and comments
                if line == "" or line.startswith("#"):
                    continue

                # Separate the setting name and value
                if "=" not in line:
                    print("Invalid line:", line)
                    continue

                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()

                # Check for unknown settings
                if key not in config:
                    print("Unknown setting:", key)
                    continue

                # Check port value
                if key == "port":
                    try:
                        port = int(value)

                        if 1024 <= port <= 65535:
                            config["port"] = port
                        else:
                            config["port"] = 8080
                            print("Invalid port. Using default.")

                    except ValueError:
                        config["port"] = 8080
                        print("Port must be a number.")

                # Check timeout value
                elif key == "timeout":
                    try:
                        timeout = int(value)

                        if timeout > 0:
                            config["timeout"] = timeout
                        else:
                            config["timeout"] = 30
                            print("Invalid timeout. Using default.")

                    except ValueError:
                        config["timeout"] = 30
                        print("Timeout must be a number.")

                # Check theme and language
                else:
                    if value != "":
                        config[key] = value
                    else:
                        config[key] = default_config[key]
                        print("Empty value. Using default.")

    except FileNotFoundError:
        print("File not found. Using default settings.")

    else:
        print("Configuration file read successfully.")

    finally:
        print("Configuration loading finished.")

    return config

# Main program
if __name__ == "__main__":

    settings = load_config("config.txt")

    print("\nFinal Configuration:")

    for key, value in settings.items():
        print(key, "=", value)