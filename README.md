# AI Career Content Factory

Monorepo for generating country-specific occupation content for Australia, Canada, United States, United Kingdom, Germany, and France.

## What This Contains

- `apps/web` - Next.js public SEO website.
- `apps/api` - FastAPI automation API.
- `packages/db` - MySQL schema.
- `pipelines` - Python research, script generation, voice generation, and video assembly pipeline.
- `prompts` - Markdown prompt templates used by the pipeline.
- `data/seeds` - CSV seed data for countries and occupations.
- `tests` - Python tests for core generation behavior.

## Local Setup

### 1. Start local services

```powershell
docker compose up -d mysql
```

MySQL will be available at:

```text
mysql+pymysql://career_content:career_content@192.168.194.135:13306/career_content
```

Connection parameters:

- Host: `192.168.194.135`
- Port: `13306`
- Database: `career_content`
- User: `career_content`
- Password: `career_content`

### 2. Run the Python CLI

From the repository root:

```powershell
pip install -e .
alembic upgrade head
python pipelines/generate.py --occupation electrician --country australia
```

This MVP command uses local mock data and writes:

- `research.json`
- `youtube_script.md`
- `short_script.md`
- `article.md`
- `metadata.json`

It also saves the generated content to MySQL by default. To generate local files only:

```powershell
python pipelines/generate.py --occupation electrician --country australia --skip-db
```

The older package CLI is still available:

```powershell
python -m pipelines.career_content_factory.cli generate --country AU --occupation software-developer
```

Write generated content to a custom folder:

```powershell
python -m pipelines.career_content_factory.cli generate --country CA --occupation nurse --output generated
```

### 3. Run the FastAPI app

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r apps/api/requirements.txt
uvicorn apps.api.app.main:app --reload --port 8000
```

Example request:

```powershell
Invoke-RestMethod -Method Post http://localhost:8000/generate `
  -ContentType "application/json" `
  -Body '{"country_code":"US","occupation_slug":"software-developer"}'
```

### 4. Run the Next.js app

```powershell
cd apps/web
npm install
npm run dev
```

Open `http://localhost:3000`.

### 5. Run tests

```powershell
python -m unittest discover tests
```

## Docker Compose

Run the full local stack after installing app dependencies:

```powershell
docker compose up --build
```

Services:

- Web: `http://localhost:3000`
- API: `http://localhost:8000`
- MySQL: `192.168.194.135:13306`

## Generation Flow

1. Load country and occupation seed records from CSV.
2. Build a research brief using country-specific labor market context.
3. Render Markdown prompt templates.
4. Produce a long-form article, video script, voice plan, and video assembly manifest.
5. Write artifacts under `generated/{country}/{occupation}/`.

The current implementation uses deterministic placeholder pipeline stages so development can proceed without paid APIs. Each stage is isolated so LLM research, TTS, and video rendering providers can be added later behind stable interfaces.
