# CarePharm

A web app for a small independent pharmacy and its patients. Built with Django and SQLite for the
EECE 430 project at AUB.

## Run with Docker

```bash
docker build -t carepharm .
docker run -p 8000:8000 carepharm
```

Then open http://localhost:8000/.

## Run without Docker

Uses Python 3.12.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

The AI assistant needs a Gemini API key. Copy `.env.example` to `.env` and put the key after `GEMINI_API_KEY=`.
Never commit `.env`. Everything else works without it.

## Demo deployment

Every push to `main` runs the tests on GitHub, then publishes the image `ghcr.io/marcelhassankassem-dev/carepharm:latest`
and replaces the demo on the computer that runs the team's self-hosted runner. The demo opens at
http://localhost:8000/ on that computer, with fresh demo data after each deploy. Pull requests only run the tests.

To set up that computer once (Windows):

1. Start Docker Desktop and make sure it uses Linux containers:
   `docker info --format "Docker server: {{.ServerVersion}} | Container OS: {{.OSType}}"` must show `linux`.
2. Copy `.env.example` to `C:\Users\<you>\carepharm.env` (outside the project) and fill in `GEMINI_API_KEY`.
   Every deploy reads this file.
3. On GitHub, open the repository's Settings → Actions → Runners → New self-hosted runner, and choose Windows, x64.
4. In PowerShell, make a folder outside the project, then run GitHub's Download commands in it:

   ```powershell
   New-Item -ItemType Directory -Path C:\actions-runner
   Set-Location C:\actions-runner
   ```

5. Run GitHub's Configure command in that folder. Keep the default runner group and work folder, name the runner
   `carepharm-local`, add the label `carepharm-deploy`, and answer N to running it as a service.
6. Start the runner, and leave this window open whenever the demo should update:

   ```powershell
   .\run.cmd
   ```

7. In Settings → Actions → General, under fork pull request workflows, choose "Require approval for all external
   contributors", so nobody outside the team can run code on this computer.

## Run the tests

```bash
python manage.py test
```

## Demo logins

The password for every demo user is `carepharm123`. These accounts exist only for the demo.

| Username | Who | Role |
|---|---|---|
| `nadim` | Owner and pharmacist, can open the Django admin | Owner |
| `rana` | Pharmacist | Pharmacist |
| `karim` | Assistant | Assistant |
| `samira` | Patient | Patient |
| `maya` | Patient | Patient |
| `omars_father` | Patient | Patient |
| `omar` | Caregiver, with no patient record of his own | Patient |

Ahmad is a demo patient with no login.

Patients sign in at `/login/` and staff at `/login/staff/`. The owner manages staff accounts at `/staff/`, and medicines and drug classes at `/admin/`.
