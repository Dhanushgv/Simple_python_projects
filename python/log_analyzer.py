class LogAnalyzer:
    def __init__(self, filename):
        self.filename = filename

    def analyze(self):
        error_count = 0
        warning_count = 0
        info_count = 0
        messages = {}

        try:
            with open(self.filename, "r") as f:
                for line in f:
                    parts = line.strip().split(" ", 1)

                    if len(parts) < 2:
                        continue

                    level, message = parts

                    # Count levels
                    if level == "ERROR":
                        error_count += 1
                    elif level == "WARNING":
                        warning_count += 1
                    elif level == "INFO":
                        info_count += 1

                    # Count messages
                    if message in messages:
                        messages[message] += 1
                    else:
                        messages[message] = 1

            print("Errors:", error_count)
            print("Warnings:", warning_count)
            print("Info:", info_count)

            print("\nMessage Frequency:")
            for msg, count in messages.items():
                print(msg, ":", count)

        except FileNotFoundError:
            print("Log file not found")


analyzer = LogAnalyzer("log.txt")
analyzer.analyze()