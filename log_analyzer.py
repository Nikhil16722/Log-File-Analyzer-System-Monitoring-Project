error_count = 0

with open("server.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            error_count += 1
            print("Found Error ->", line.strip())

print("\nTotal Errors Found:", error_count)
