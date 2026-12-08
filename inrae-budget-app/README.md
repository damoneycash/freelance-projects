# 📊 INRAE Budget Explorer — Freelance data automation

Streamlit application built during a freelance mission for **INRAE** (French National Research Institute for Agriculture, Food and Environment, Dijon). It turns a complex internal Excel workbook of research budgets into an interactive tool that finance staff can query in a few clicks.

**Stack:** Python · pandas · NumPy · openpyxl · Streamlit

## Problem

Budget follow-up relied on a large Excel file mixing project deadlines and analytical accounting lines. Answering simple questions ("which missions of this scientist expire soon?", "how much is committed on this analytical line?") meant manual filtering across several sheets.

## What the app does

| Page | Purpose |
| --- | --- |
| **Accueil** (`presentation.py`) | Key figures and the list of missions about to expire |
| **Par ligne analytique** (`Mission_par_Ligne_analytique.py`) | All missions attached to one analytical budget line |
| **Par scientifique** (`Mission_par_Scientifique.py`) | All missions and amounts linked to one researcher |
| **Table complète** (`Table_complete.py`) | The full cleaned dataset, sortable and filterable |

Under the hood:

- Parses two sheets of the source workbook (project end dates, analytical and budget data).
- Splits raw blocks using INRAE's internal markers (e.g. `BPP`) and turns them into structured records.
- Normalises text statuses (`Terminé`, `PROLONGE`, …) into dates or explicit placeholders.
- Supports filtering and sorting by date, amount, scientist or analytical line.

## Run it

```bash
pip install -r requirements.txt
streamlit run app_excel.py
```

The app expects an Excel file following INRAE's internal layout (`Cible.xlsx`). **No real data is included in this repository.**

## Context

Developed in 2023 as a freelance contract with the INRAE team in Dijon, France.

## License

Proprietary: developed under a freelance contract for INRAE. Shared for portfolio purposes only; no distribution, reproduction or commercial use without prior written consent.
