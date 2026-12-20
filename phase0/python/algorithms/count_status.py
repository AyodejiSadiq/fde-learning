def main():
    statuses = ["interview", "applied", "rejected", "applied", "offer", "applied"]
    print(count_by_status(statuses))
    print(count_by_status_fast(statuses))


# Short version: counts each different status once
def count_by_status(statuses):
    return {status: statuses.count(status) for status in set(statuses)}


# Tally version: goes through the list only once
def count_by_status_fast(statuses):
    counts = {}
    for status in statuses:
        if status in counts:
            counts[status] += 1
        else:
            counts[status] = 1
    return counts
main()
