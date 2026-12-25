# DecodeLabs Data Analytics – Project 4: Data Visualization

## Objective
Turn the cleaned order dataset from Projects 1–3 into clear visual insights and a concise business narrative.

## Dataset
- 250 records; synthetic practice data.
- Source file: `data/cleaned_orders.csv`.
- Revenue is derived as `Quantity × Unit_Price`.

## Visuals
1. Revenue by product – horizontal bar chart for category comparison.
2. Monthly revenue trend – line chart for change over time.
3. Orders by fulfilment status – horizontal bar chart for status comparison.
4. Revenue by city label – exploratory chart; city labels have not been normalized.

## Main findings
- Total calculated revenue: 971,953.14
- Highest-revenue product: Soundwave
- Highest-revenue month: 2024-02
- Most frequent status: Delivered

See `outputs/key_findings.txt` and `report.pdf` for the full interpretation and limitations.

## Rebuild
Install dependencies:
```bash
pip install -r requirements.txt
```
Run:
```bash
python src/create_visualizations.py
```

## Data integrity and limitations
This is synthetic practice data, not real DecodeLabs/company data. Revenue is calculated, not supplied. City name variants have not been consolidated. Charts are descriptive and do not establish causation.
