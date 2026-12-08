# 📊 INRAE HR Needs Explorer — Freelance data automation

Streamlit application built during a freelance mission for **INRAE** (French National Research Institute for Agriculture, Food and Environment) to help the HR and Finance departments explore staffing-needs spreadsheets without manual Excel work.

**Stack:** Python · pandas · NumPy · openpyxl · Streamlit

## What the app does

| Page | Purpose |
| --- | --- |
| **Besoins individuels** (`besoin_individuel.py`) | Per-agent view: select a unit (pôle) and an agent to see their details, or list every agent of the unit |
| **Besoins collectifs** (`besoincollectif.py`) | Unit-level view: upload a workbook and explore aggregated needs per team or pôle |

Features:

- Excel upload and parsing of the relevant worksheets (openpyxl).
- Data cleaning and structuring with pandas and NumPy.
- Interactive filters by pôle and agent.
- Clean, sorted tables to support managers' decisions.

## Run it

```bash
pip install -r requirements.txt
streamlit run app_excel.py
```

The app expects `.xlsx` files following INRAE's internal layout. **The code is anonymised and no real data is included in this repository.**

## Context

Built in 2023 during a freelance mission with INRAE's HR and Finance departments, as part of a wider digitalisation effort: data centralisation, easier reporting for managers and fewer manual entry errors.

## Contact

Damien Lemoine · [LinkedIn](https://www.linkedin.com/in/damien-lemoine-682b091ab)

## License

Shared for demonstration purposes only. Internal logos and styles remain the property of INRAE. Do not reuse for commercial applications without prior permission.
