import sys
import requests

KEYWORDS = ["solutions", "forward deployed", "implementation", "customer", "applied ai"]
US_MARKERS = [", ca", ", ny", ", wa", ", tx", ", il", ", ma", ", dc", "united states", "usa"]


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python3 job_board.py COMPANY")
    company = sys.argv[1]

    jobs = get_jobs(company)
    matches = filter_jobs(jobs, KEYWORDS)
    matches = filter_locations(matches, US_MARKERS)

    print(f"{len(matches)} of {len(jobs)} {company} jobs match")
    for job in matches:
        print(f"- {job['title']} | {job['location']['name']}")
        print(f"  {job['absolute_url']}")


def get_jobs(company):
    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"
    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        sys.exit("Couldn't connect. Check your internet connection and the URL.")
    if response.status_code != 200:
        sys.exit(f"Couldn't find a job board for '{company}'")
    return response.json()["jobs"]


def filter_jobs(jobs, keywords):
    matches = []
    for job in jobs:
        title = job["title"].lower()
        for word in keywords:
            if word in title:
                matches.append(job)
                break
    return matches


def filter_locations(jobs, markers):
    matches = []
    for job in jobs:
        location = job["location"]["name"].lower()
        for marker in markers:
            if marker in location:
                matches.append(job)
                break
    return matches


main()
