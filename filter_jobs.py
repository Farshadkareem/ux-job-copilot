import json


def load_json(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def filter_jobs(jobs, prefs):
    matching_jobs = []
    max_exp = prefs["max_experience_years"]
    skip_words = [word.lower() for word in prefs["skip_keywords"]]

    for job in jobs:
        # 1. Check minimum experience number
        if job.get("min_experience_years", 0) > max_exp:
            continue

        # 2. Check for blocked keywords in title, salary, or description
        combined_text = (
            f"{job['title']} {job['salary']} {job['description']}".lower()
        )
        if any(word in combined_text for word in skip_words):
            continue

        matching_jobs.append(job)

    return matching_jobs


if __name__ == "__main__":
    prefs = load_json("sample_preferences.json")
    jobs = load_json("sample_jobs.json")
    matched = filter_jobs(jobs, prefs)

    print(f"Found {len(matched)} matching job(s):")
    for job in matched:
        print(f"- {job['title']} at {job['company']} ({job['salary']})")