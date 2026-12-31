import csv
import os
from datetime import date

TRACKER_FILE = "tracker.csv"
OUTPUTS_DIR = "outputs"
HEADERS = ["date", "id", "company", "title", "url", "status"]
ALLOWED_STATUSES = {"drafted", "applied", "replied", "rejected"}


def load_seen_urls(filepath=TRACKER_FILE):
    if not os.path.exists(filepath):
        return set()
    with open(filepath, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return {row["url"] for row in reader if row.get("url")}


def save_draft_file(job, content, outputs_dir=OUTPUTS_DIR):
    os.makedirs(outputs_dir, exist_ok=True)
    safe_company = job["company"].lower().replace(" ", "_")
    filename = f"{job['id']}_{safe_company}.txt"
    filepath = os.path.join(outputs_dir, filename)
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)
    return filepath


def log_job(job, status="drafted", filepath=TRACKER_FILE):
    if status not in ALLOWED_STATUSES:
        raise ValueError(f"Invalid status: {status}. Use one of {ALLOWED_STATUSES}")

    file_exists = os.path.exists(filepath)
    with open(filepath, "a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(
            {
                "date": date.today().isoformat(),
                "id": job["id"],
                "company": job["company"],
                "title": job["title"],
                "url": job["url"],
                "status": status,
            }
        )


if __name__ == "__main__":
    sample_job = {
        "id": 1,
        "company": "FinFlow Demo",
        "title": "Junior Product Designer",
        "url": "https://example.com/jobs/1",
    }
    draft_path = save_draft_file(sample_job, "Sample draft content for testing.")
    seen = load_seen_urls()
    if sample_job["url"] not in seen:
        log_job(sample_job, status="drafted")
        print(f"Saved draft to {draft_path} and logged to {TRACKER_FILE}.")
    else:
        print(f"Skipped duplicate: {sample_job['url']} is already in {TRACKER_FILE}.")