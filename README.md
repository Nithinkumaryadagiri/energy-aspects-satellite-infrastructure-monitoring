# Satellite Infrastructure Monitoring and Storage Estimation Analytics

Synthetic-data learning project built for interview preparation. Industry-style design with validation, metrics, monitoring and documented limitations. No production, employer or personal data is used, and results must not be presented as production outcomes.

## Architecture
```mermaid
flowchart LR
 A[Synthetic source data] --> B[Validation and quality gate] --> C[Feature and metric computation] --> D[Model or decision logic] --> E[Evaluation and monitoring] --> F[Analyst reporting]
```

## What it does
- Tracked infrastructure objects such as storage tanks and solar arrays across repeated satellite observations, estimating capacity utilisation from visible fill indicators and reconciling counts against site level reference data.
- Built time series anomaly detection on utilisation and object counts using rolling medians and robust z scores, separating genuine operational change from cloud cover, shadows and seasonal appearance effects.
- Summarised site level trends with confidence flags based on observation quality and revisit gaps, giving energy analysts a ranked review queue instead of raw detections requiring manual inspection.

## Technologies
Python, pandas, SQL, Time Series, Anomaly Detection

The runnable demo uses only the Python standard library so it executes anywhere. In a production setting the same logic would sit behind pandas and SQL feature tables, scheduled orchestration, dashboarding and alerting, with access controls and data contracts at each boundary.

## Run
```bash
python3 main.py
python3 -m unittest test_main.py
```

## Limitations
Synthetic data cannot prove real world performance. Thresholds, labels and distributions are illustrative and would need validation on representative labelled data, stakeholder review and monitoring for drift before any operational use.
