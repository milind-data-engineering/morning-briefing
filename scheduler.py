import schedule
import time
from datetime import datetime
from agent import run_agent

def job():
    print(f"\nScheduler triggered at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    run_agent()

# Schedule for 5am every day
schedule.every().day.at("05:00").do(job)

print("Scheduler running — agent will fire at 5:00 AM daily.")
print("Press Ctrl+C to stop.\n")

# Run immediately once on startup so you can test it
print("Running agent now for initial test...")
run_agent()

# Then keep waiting for 5am
while True:
    schedule.run_pending()
    time.sleep(60)