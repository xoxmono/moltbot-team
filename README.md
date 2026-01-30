# Moltbot Team

This repository contains the **Moltbot Team** scaffold for the HAIS (Hospital AI System) project. It is organized by role:

- `ba/` – Business Analyst / Requirements
- `ai/` – Machine Learning models and inference service
- `backend/` – API gateway and integration with HAPI FHIR
- `guard/` – Safety, compliance, and security utilities
- `ux/` – Visual frontend (React + TypeScript) for clinicians

The stack is orchestrated with **Docker Compose** (or later migrated to k3s/Helm). All services have resource limits, health‑checks, and audit logging ready for PDPA compliance.
