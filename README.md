# TRAIL — AI Governance & Compliance

**A clearer path to AI governance.**

TRAIL is a prototype workspace for organisations that need a traceable view of AI systems, preliminary risk indicators, governance controls, evidence records and review actions.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy a public demo with Streamlit Community Cloud
1. Sign in at https://share.streamlit.io/
2. Choose **Create app** and connect this GitHub repository.
3. Select branch `main` and main file path `app.py`.
4. Deploy. Streamlit will provide a public URL.

## Demo workflow
1. Explore the Northstar Group dashboard.
2. Inspect the recruitment or credit system in the AI inventory.
3. Run a preliminary risk screening.
4. Review governance control themes.
5. Add an evidence record.
6. Generate and download a governance report.

## Scope and limitations
- All sample organisation and system records are illustrative.
- Risk screening is simplified triage, not a definitive EU AI Act classification.
- Control themes are indicative; verify applicable requirements against current authoritative standards, legislation and guidance.
- An evidence-register entry is metadata, not proof of implementation.
- TRAIL does not certify an organisation, guarantee compliance or replace qualified legal/compliance review.
- Demo data is held in Streamlit session state, not a production database.

## Fetch.ai agent
This Streamlit workspace is the first prototype layer. The Fetch.ai/uAgents hireable agent integration is a separate workstream and must be connected and tested before presenting TRAIL as a functioning ASI:One agent.
