# KeepAlive Manager

A Python-based automation tool for managing scheduled HTTP requests through [cron-job.org](https://cron-job.org/). It synchronizes locally defined application configurations with remote cron jobs, allowing users to create and update scheduled requests automatically.

## Features

- **YAML Configuration:** Define applications, URLs, execution intervals, and enabled status in a YAML file.
- **Automatic Synchronization:** Compare local configurations with existing cron-job.org jobs.
- **Job Creation:** Automatically register new scheduled HTTP requests.
- **Job Updates:** Update existing jobs when their configuration changes.
- **Job Deletion:** Delete scheduled jobs by their remote job IDs.
- **Environment Variables:** Securely manage API credentials using a `.env` file.
- **HTTP Communication:** Interact with the cron-job.org API using HTTPX.

## Project Structure

```text
keepalive-manager/
├── config/
│   └── apps.yaml
├── src/
│   └── keep_alive/
│       ├── __init__.py
│       ├── config.py
│       ├── cron_client.py
│       ├── manager.py
│       └── main.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## Technologies Used

- Python
- uv
- HTTPX
- PyYAML
- python-dotenv
- cron-job.org API

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/keepalive-manager.git
cd keepalive-manager
```

### 2. Install dependencies

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
CRON_API_KEY=your_cron_job_org_api_key
```

Obtain your API key from your cron-job.org account.

### 4. Configure applications

Edit `config/apps.yaml` to define the applications you want to schedule.

Example:

```yaml
apps:
  - name: "My Application"
    url: "https://example.com/health"
    interval: 15
    enabled: true
```

Configuration fields:

| Field      | Description |
|---         |---       |
| `name`     | Application name |
| `url`      | Public HTTP endpoint to request |
| `interval` | Execution interval in minutes |
| `enabled`  | Whether the scheduled job should be enabled |

The interval must be a positive divisor of 60.

## Usage

Run the application:

```bash
uv run python -m src.keep_alive.main
```

The manager reads the local configuration, retrieves existing cron-job.org jobs, and synchronizes them accordingly.

## How It Works

1. The application loads its configuration from `apps.yaml`.
2. It authenticates with cron-job.org using the API key stored in `.env`.
3. It retrieves existing remote jobs.
4. It compares the remote jobs with the local configuration.
5. It creates missing jobs and updates jobs whose settings have changed.
6. cron-job.org independently executes the scheduled HTTP requests.

**Note:** KeepAlive Manager only needs to run when synchronizing configurations. Once jobs have been registered, cron-job.org handles their execution independently. Scheduled requests do not guarantee that a hosting provider will keep a service awake; this depends on the provider's policies.

## Security

- Never commit your `.env` file or expose your API key.
- Keep credentials in environment variables.
- Use `.env.example` to document required environment variables without including real credentials.

## License

Choose a license before distributing or accepting contributions. A common choice for open-source projects is the MIT License.