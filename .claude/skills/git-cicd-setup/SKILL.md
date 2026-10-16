# Skill: Git + CI/CD Setup

Use this skill when setting up git and GitHub Actions CI/CD for any repo in the RedInk ecosystem. It covers two project types: **Node.js + Firebase Hosting** (redink-ui pattern) and **Python + no deploy** (qqq-anomaly-lab pattern).

---

## Step 1 — Audit the repo

Before creating anything, run:

```bash
git status
git log --oneline -5
ls .github/workflows/ 2>/dev/null || echo "no workflows yet"
cat .gitignore 2>/dev/null || echo "no .gitignore"
```

Note:
- Any uncommitted or untracked files that should be staged
- Whether CI workflows already exist (don't duplicate)
- Whether `.gitignore` covers the project type (see templates below)

---

## Step 2 — Ensure .gitignore is complete

### Node.js projects
```
.DS_Store
node_modules/
*.log
.env*
.firebaserc
coverage/
dist/
```

### Python projects
```
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
.Python
*.so
build/
dist/
*.egg-info/
.eggs/

# Virtual env
.venv/
venv/

# Tooling caches
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/

# Jupyter
.ipynb_checkpoints/

# Data and model artifacts
data/raw/*
data/processed/*
models/*
reports/*

# Keep directory structure
!data/raw/.gitkeep
!data/processed/.gitkeep
!models/.gitkeep
!reports/.gitkeep

# Secrets and credentials
.env*
*.json.key
*-credentials.json
*-service-account.json

# IDE
.DS_Store
.idea/
.vscode/
```

---

## Step 3 — Create GitHub Actions workflows

### Pattern A — Node.js + Firebase Hosting (redink-ui)

**`.github/workflows/ci.yml`** — runs on every PR to main:
```yaml
name: CI

on:
  pull_request:
    branches: [main]

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: npm

      - name: Install dependencies
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Test
        run: npm test
```

**`.github/workflows/deploy.yml`** — runs on push to main (auto-deploys to Firebase):
```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-node@v4
        with:
          node-version: 20
          cache: npm

      - name: Install dependencies
        run: npm ci

      - name: Lint
        run: npm run lint

      - name: Test
        run: npm test

      - name: Deploy to Firebase Hosting
        run: npx firebase-tools deploy --only hosting --token "$FIREBASE_TOKEN" --non-interactive
        env:
          FIREBASE_TOKEN: ${{ secrets.FIREBASE_TOKEN }}
```

**Required GitHub secret:** `FIREBASE_TOKEN`
- Generate with: `npx firebase-tools login:ci`
- Add at: `https://github.com/sheldongomes1/<repo>/settings/secrets/actions`

**Required files (not committed to git):**
- `.firebaserc` — local only, in .gitignore. Contains: `{"projects": {"default": "<firebase-project-id>"}}`
- `firebase.json` — **IS committed**. Defines hosting config (public dir, ignore list, rewrites).

---

### Pattern B — Python pipeline, no deploy (qqq-anomaly-lab pattern)

**`.github/workflows/ci.yml`** — runs on every PR to main:
```yaml
name: CI

on:
  pull_request:
    branches: [main]

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install -e ".[dev]"

      - name: Lint
        run: ruff check .

      - name: Test
        run: pytest
```

No deploy workflow — Python pipelines run manually or via Cloud Scheduler. If Cloud Run deploy is needed in future, add a `deploy.yml` that builds and pushes a Docker image.

**Required in pyproject.toml:**
```toml
[project.optional-dependencies]
dev = [
  "pytest>=8.0",
  "ruff>=0.6"
]

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100
target-version = "py310"
```

---

## Step 4 — Stage and push

```bash
# Stage specific files — never use git add -A blindly
git add .github/workflows/ci.yml
git add .gitignore
# add any other relevant files

git status  # review before committing

git commit -m "chore: add GitHub Actions CI workflow"

git push origin main
```

---

## Step 5 — Verify

After pushing:
1. Go to `https://github.com/sheldongomes1/<repo>/actions` — confirm the workflow appears
2. For deploy workflows: create a test PR to verify CI runs clean
3. For Firebase deploy: push to main and confirm the deploy job succeeds

---

## Ecosystem repos and their patterns

| Repo | Pattern | Deploy target | Status |
|------|---------|---------------|--------|
| redink-ui | Node.js + Firebase | redink-ui-prod.web.app | CI + Deploy ✅ |
| qqq-anomaly-lab-repo | Python, no deploy | — | CI ✅ (after this skill applied) |
| scoring-pipeline | Python, no deploy | — | Not set up yet |
| qqq-eval-suite | Python, no deploy | — | Not set up yet |
