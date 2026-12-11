import httpx
from typing import Any

class CronClient:
    base_url= 'https://api.cron-job.org/'

    def __init__(self, api_key: str):
        if not api_key:
            raise ValueError("API key is required.")

        self.client = httpx.Client(
            base_url=type(self).base_url,
            headers={
                "Authorization": f'Bearer {api_key}',
                'Accept': 'application/json'
            },
            timeout=10

        )

    def get_jobs(self):
        response = self.client.get('/jobs')

        response.raise_for_status()

        return response.json()

    def create_job (self, job: dict[str, Any]):
        response = self.client.put(
            '/jobs',
            json={'job': job}
        )

        response.raise_for_status()

        return response.json()['jobId']

    def update_job(self, job_id: int, job: dict[str, Any]):
        response = self.client.patch(
            f'/jobs/{job_id}',
            json={'job': job}     
        )

        response.raise_for_status()

    def delete_job(self, job_id: int):
        response = self.client.delete(f'/jobs/{job_id}')

        response.raise_for_status()

    def close(self):
        self.client.close()