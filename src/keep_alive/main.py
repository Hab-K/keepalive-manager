import os
from dotenv import load_dotenv
from src.keep_alive.config import load_config
from src.keep_alive.cron import CronClient
from src.keep_alive.manager import CronManager


def main():
    load_dotenv()

    api_key = os.getenv('CRON_API_KEY')

    if not api_key:
        raise ValueError("Cron API KEY is missing!")

    config = load_config()
    cron = CronClient(api_key)
    manager = CronManager(cron, config['apps'])

    try:
        response = manager.sync_jobs()
        print(response)

    finally:
        cron.close()



if __name__ == '__main__':
    main()