from src.keep_alive.config import load_config

class CronManager:
    def __init__(self, cron_client, apps):
        self.cron_client = cron_client
        self.apps = apps

    def generate_schedule(self, interval: int) -> dict:

        if interval <= 0 or 60 % interval != 0:
            raise ValueError(
                "Interval must be a positive divisor of 60."
            )

        return {
            "timezone": "UTC",
            "expiresAt": 0,
            "minutes": list(range(0, 60, interval)),
            "hours": [-1],
            "mdays": [-1],
            "months": [-1],
            "wdays": [-1]
        }

    def generate_cron_dict(self):

        cron_apps = []

        for app in self.apps:
            schedule = self.generate_schedule(app.get('interval'))
            cron_app = {
                "title": app.get('name'),
                "url": app.get('url'),
                "enabled": app.get('enabled'),
                "schedule": schedule
            }
            cron_apps.append(cron_app)

        return cron_apps

    def compare_jobs(self, app, job) -> bool:
        return (app['title'] == job['title'] and 
                app['enabled'] == job['enabled'] and 
                app['schedule'] == job['schedule'])

    def sync_jobs(self) -> dict:
        apps = self.generate_cron_dict()
        jobs = []

        cron_apps = self.get_jobs()

        for app in apps:
            remote_job = next((job for job in cron_apps if app['url'] == job['url'] ), None)
            
            if remote_job:
                if not self.compare_jobs(app, remote_job):
                    self.cron_client.update_job(remote_job['jobId'], app)

                continue

            if not app['enabled']:
                continue

            job_id= self.cron_client.create_job(app)
            jobs.append({
                'title': app['title'],
                'job_id': job_id
            })

        return jobs

    def delete_job(self, job_id):
        self.cron_client.delete_job(job_id)

    def get_jobs(self):
        cron_res = self.cron_client.get_jobs()
        cron_apps = cron_res['jobs']

        return cron_apps