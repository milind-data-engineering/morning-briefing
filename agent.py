import json
import os
from datetime import datetime
from youtube import fetch_all_videos
from summarizer import summarize_all
from emailer import send_email

def run_agent():
    print(f"\n{'='*50}")
    print(f"Morning Briefing Agent — {datetime.now().strftime('%B %d, %Y')}")
    print(f"{'='*50}\n")

    # Step 1: Fetch videos and transcripts
    print("STEP 1: Fetching recent videos...")
    videos = fetch_all_videos()
    print(f"\nFound {len(videos)} videos with transcripts\n")

    if not videos:
        print("No new videos found in the last 24 hours.")
        return []

    # Step 2: Summarize with Claude + run evals
    print("STEP 2: Summarizing with Claude...")
    summaries = summarize_all(videos)
    print(f"\n{len(summaries)} summaries passed eval\n")

    # Step 3: Save to JSON for the dashboard
    output = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "generated_at": datetime.now().isoformat(),
        "total_videos": len(videos),
        "summaries": summaries
    }

    os.makedirs("dashboard", exist_ok=True)
    with open("dashboard/briefing.json", "w") as f:
        json.dump(output, f, indent=2)
    print("Saved to dashboard/briefing.json")

    # Step 4: Send email digest
    if summaries:
        print("\nSTEP 3: Sending email digest...")
        send_email(output)

    return summaries

if __name__ == "__main__":
    run_agent()