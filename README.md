# SP26 Team 06 — Ministry of Jokes

**Course:** CSCI-P465/565 Software Engineering — Indiana University
**Org:** [csci-p465-p565](https://github.iu.edu/csci-p465-p565)
**Semester:** Spring 2026

---

## Getting Started

Clone this repository:

```bash
git clone git@github.iu.edu:csci-p465-p565/sp26-team-06-moj.git
cd sp26-team-06-moj
```

Your first task is **ICEX_MJ01** — see Canvas (Week 8) for instructions.

---

## Repository Conventions

**Branches**
- `main` — protected; merge via pull request only
- Feature work: `feature/short-description`
- Bug fixes: `fix/short-description`

**Pull Requests**
- At least one teammate must review and approve before merge
- PR description must reference the ICEX or assignment it addresses
- CI must pass before merge

**Commits**
- Imperative present tense: "Add joke submission endpoint" not "Added..."
- Reference the assignment (e.g. `ICEX_MJ03`) when applicable

---

## Access

| Who | Permission | Why |
|---|---|---|
| Team 06 members | Write | Your working repository |
| Course graders (`graders` team) | Maintain | PR review and assignment evaluation |
| Instructor | Maintain (via `graders`) | Course oversight |

This access model mirrors standard professional practice: your team owns the
work; the organization retains administrative oversight. Grader access to your
repository is expected and normal — it is the mechanism by which your work is
evaluated, not surveillance.

---

## Offboard Notice

This repository will be **archived** (read-only, not deleted) one semester
after the course ends. Before that date, fork or clone it to your personal
GitHub account if you want to keep a copy of your work.

**Offboard target:** end of Fall 2026 semester



# Getting Started

## Run the full stack
docker compose up

## Run database migrations (first time)
docker compose exec backend flask db upgrade

## Access services
- Backend: http://localhost:5000
- Frontend (React): http://localhost:5173

## Pull Ollama model
docker compose exec ollama ollama pull llama3.2:1b

Note: The `.env` file is git-ignored because it may contain sensitive or production secrets. The `.env.example` file is committed as a safe template.
