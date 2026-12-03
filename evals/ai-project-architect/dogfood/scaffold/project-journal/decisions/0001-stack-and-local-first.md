# 0001 — Stack and local-first storage

- **Date:** 2026-12-03
- **Status:** accepted

## Context

A single-user invoicing app for solo freelancers, built with Claude Code only, no LLM at
runtime, about 5 hours a week. It needs a UI, a small database and PDF output, and it holds
client names, addresses and amounts.

## Decision

Next.js (App Router) + TypeScript, SQLite through Prisma, `@react-pdf/renderer`, Vitest.
Data lives in a local SQLite file on the owner's machine. All parts are plain code or a
library call; no custom skills, subagents or agents.

## Why

- One language (TypeScript) for UI, logic and PDF keeps context small for the AI.
- SQLite needs no server and keeps client data on the owner's machine.
- Prisma gives typed queries and migrations; switching to Postgres later for hosting is a config change.
- Every part follows a fixed rule, so the lowest rung (code) is enough.

## Alternatives considered

| Option | Why not |
|---|---|
| Hosted DB (Postgres, Supabase) from day one | Not needed for one user; puts client data off-machine |
| Spreadsheet + template | No numbering guarantees, weak status tracking |
| Python (Django/Flask) | Fine, but two languages once a JS front end is added |
| Custom agents or skills for the build | No part needs judgment; would only add token cost |

## Follow-ups

- [ ] After M1: decide on hosting and backups (Postgres + login if the app leaves the machine).
- [ ] Before adding email sending: write a decision with a confirm-each-send rule.
