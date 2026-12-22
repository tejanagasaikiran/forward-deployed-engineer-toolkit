# Forward Deployed Engineer Toolkit

A practical portfolio project showing how a Forward Deployed Engineer turns a messy customer problem into a working deployment plan.

## The customer problem
A customer wants to adopt a new platform, but their data is inconsistent, stakeholders want different outcomes, and go-live risk is unclear. This toolkit helps structure discovery, validate sample data, score deployment readiness and generate a runbook.

## What it does
- **Discovery checklist** — business goal, users, systems, data, security, success metric
- **Data validator** — checks CSV records for missing fields, duplicates and invalid emails
- **Readiness score** — weighted score across data, access, stakeholders, testing and rollback
- **Runbook generator** — produces a Markdown go-live plan with owners, checks and rollback steps
- **Value estimate** — estimates hours saved from automating a manual workflow

## Run it
```bash
python3 src/toolkit.py examples/customer.csv
python3 -m unittest discover -s tests
```

## Why this matters for FDE roles
Forward Deployed Engineering is not only coding. It is customer discovery, fast prototyping, data wrangling, stakeholder communication, deployment safety and measuring value. This project demonstrates that full loop in a small, explainable codebase.

## Honest scope
Public portfolio demo using sample data only. No employer or customer confidential information. Development was AI-assisted; I reviewed the design, tested the behaviour and can explain the trade-offs.
