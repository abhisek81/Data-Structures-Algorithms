def log_summary(logs):
    result = {}

    for log in logs:
        parts = log.split()
        log_date = parts[0][:10]  # Extract YYYY-MM-DD
        level = parts[1]          # e.g., INFO or ERROR
        user = parts[2]           # e.g., user1

        if level == "ERROR":
            if log_date not in result:
                result[log_date] = {}
            result[log_date][user] = result[log_date].get(user, 0) + 1

    return result

# Example
logs = [
    "2024-01-01T10:00:00 INFO user1",
    "2024-01-01T10:05:00 ERROR user1",
    "2024-01-01T10:10:00 ERROR user2",
    "2024-01-01T10:15:00 ERROR user2",
    "2024-01-02T09:00:00 ERROR user1",
    "2024-01-02T09:30:00 ERROR user1",
    "2024-01-02T10:00:00 INFO user2"
]
print(log_summary(logs))
# Output: {'2024-01-01': {'user1': 1, 'user2': 2}, '2024-01-02': {'user1': 2}}
