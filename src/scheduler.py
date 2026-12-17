from apscheduler.schedulers.blocking import BlockingScheduler
from fetch_data import main

if __name__ == "__main__":
    scheduler = BlockingScheduler()
    scheduler.add_job(main, "interval", hours=1)
    print("Scheduler started...")
    try:
        main()
        scheduler.start()
    except KeyboardInterrupt:
        print("Scheduler stopped.")
