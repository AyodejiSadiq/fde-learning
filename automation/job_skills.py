



import re 
import sys 
import requests

TITLE_WORDS = ["solutions", "forward deployed", "applied ai", "deployment", "customer engineer", "implementation"]
SKILLS = ["python", "sql", "typescript", "javascript", "java", "api", "aws", "gcp", "azure",
          "kubernetes", "docker", "terraform", "llm", "agent", "rag", "eval", "prompt",
          "salesforce", "spark", "pandas", "linux", "git", "data pipeline", "customer-facing"]


def main():
    companies = argv[1:]
    if not companies:
        sys.exit("Usage: python3 skill_counter.py COMPANY...]")

    postings = []
    for company in companies:
        postings.extend(get_postings(company))

    counts = count_skills(postings,SKILLS)
    print(f"skilld mentioned accross{len(postings)} matching postings:")
    for skill, n in sorted(counts.items(), key=lambda pair:pair[1], reverse = True):
        percent = round(n / len(postings) * 100)
        print(f"{skill:15} {n:3} ({percent}%)")

def get_postings(company):
    url =  f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs?content=true"
    response = requests.get(url, timeout=20)
    if response.status_code != 200:
        print(f"Skipping' {company}': no job board found")
        return []
    texts = []
    for job in response.json()["jobs"]:
        title = job["title"].lower()
        if any(word in title for word in TITLE_WORDS):
            texts.append(clean(job["content"]))
    print(f"{company}: {len(texts)} matching postings")
    return texts 

def clean(html):
    text = re.sub(r"&lt;*?&gt;|<.*?>"," ",html)
    return text.lower()

def count_skills(postings, skills):
    counts = {}
    for skill in skills:
        counts[skill]=0
        for text in postings:
            if re.search(r"\b" + re.escape(skill), text):
                counts[skill]+=1
    return counts
