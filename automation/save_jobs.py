import csv
import datetime
import requests
import sys
import os 


KEYWORDS = ["solutions", "forward deployed", "implementation", "customer", "applied ai"]
US_MARKERS = [", ca", ", ny", ", wa", ", tx", ", il", ", ma", ", dc", "united states", "usa"]
SAVE_FILE = "seen_jobs.csv"

def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 new_jobs.py COMPANY")
        company = sys.argv[1]

        jobs = get_jobs(company)
        matches = [job forjob in jobs if matches_title(job) and in_us(job)]

        seen_ids = load_seen_ids(SAVE_FILES)
        new_jobs = [job for job in matches if str(job["id"]) not in seen_ids]

        print(f"{len(new_jobs)} new of {len(matches)} matching {company} jobs")
        for job in new_jobs:
            print(f"-{job["title"]} | {job['location']['name']}")
            print(f" {job['absolute_url']}")

        save_jobs(SAVE_FILE, company, new_jobs)


def get_jobs(company):
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    try:
        response = requests.get(url, timeout = 30)
    except requests.exceptions.RequestException:
        sys.exit("couldn't connect, Check your internet connection")
    if response.status_code !=200:
        sys.exit(f"Counldn't find a job board for ' {company}'")
    return response.json()['jobs']

def matches_title(job):
    title = job["title"].lower()
    return any(word in title for word in KEYWORDS)

def in_us(job):
    location = job["location"]["name"].lower()
    return any(marker in location for marker in US_MARKERS)

def load_seen_ids(filename):
    if not os.path.exists(filename):
        return set()
    with open(filename) as file:
        reader = csv.DictReader(file)
        return {row["id"] for row in reader}


def save_jobs(filename, company, jobs):
    is_new_file = not os.path.exists(filename)
    with open(filename, "a", newline=" ") as file:
        writer = csv.DictWriter(file, fieldnames=["id", "company", "title", "location", "url", "first_seen"])
        if is_new_file:
            writer.writeheader()
        for job in jobs:
            writer.writerow({
                "id": job["id"],
                "company": company,
                "title": job["title"],
                "location": job["location"]["name"],
                "url": job["absolute_url"],
                "first_seen": datetime.date.today(),
            })


main()

