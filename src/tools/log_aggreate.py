from collections import Counter

def aggregate_logs(logs: list) -> dict:
    keywords = ["ERROR", "WARN", "timeout", "failed"]
    counter = Counter()

    for log in logs:
        for k in keywords:
            if k.lower() in log.lower():
                counter[k] += 1

    return dict(counter)
