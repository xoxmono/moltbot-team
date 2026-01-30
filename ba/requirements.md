# Moltbot Team Requirements

## Roles & Responsibilities
- **MoltBA**: Gather clinical workflow requirements, define data schema, write user stories.
- **MoltAI**: Develop ML models, ensure explainability (SHAP), package as Docker image.
- **MoltBackend**: Expose REST API (FastAPI) for model inference, integrate with HAPI FHIR, handle authentication.
- **MoltGuard**: Validate inputs, enforce PDPA compliance, audit logging, security scanning.
- **MoltUX**: Build clinician UI (React+TS), display alerts with explanations, handle OIDC login.

## MVP Scope (Week 1)
- End‑to‑end flow: FHIR Observation → MoltAI inference → MoltUX alert.
- All services containerized, health‑checked, resource‑limited.
