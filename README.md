---
license: cc-by-4.0
language:
- en
task_categories:
- tabular-classification
- tabular-regression
size_categories:
- n<1K
tags:
- civic-data
- building-permits
- municipal-apis
- proptech
- tabular
- parquet
configs:
- config_name: default
  data_files:
  - split: train
    path: data/us-municipal-permit-portals-benchmark.parquet
---

# US Municipal Building Permit Portals: Vendor Lock-In & Schema Coverage Across 200 Cities

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24826467.svg)](https://doi.org/10.5281/zenodo.24826467)

An empirical census of 200 US municipal building permit systems spanning all 50 states & DC (~66.2M residents) across 7 mutually incompatible civic software vendors.

## Key Empirical Findings

- **High Vendor Fragmentation:** Two proprietary ecosystems account for **71.5%** of covered cities: `Tyler EnerGov` (74 cities) and `Esri ArcGIS` (69 cities), followed by `Socrata` (37), `Accela` (11), `CKAN` (5), `OpenDataSoft` (3), and `Carto` (1).
- **Analytical Field Asymmetry:** Only **43.5%** of municipal portals expose project dollar valuations (`estimated_cost`), whereas **71.0%** expose commercial contractor business names and **62.5%** expose tax assessor APNs (`parcel_id`). Mean completeness is **2.79 / 5**.
- **Council Rezoning Linkage:** **32** major cities expose paired Granicus Legistar council/zoning agenda feeds alongside live permit tracking.

## Repository Contents & Quickstart

- `data/us-municipal-permit-portals-benchmark.csv` (200 rows, UTF-8 CSV)
- `data/us-municipal-permit-portals-benchmark.parquet` (ZSTD Apache Parquet with column metadata)
- `data/us-municipal-permit-portals-benchmark.json` (clean JSON array)
- `datapackage.json` (Frictionless Tabular Data Package)
- `notebooks/exploratory_analysis.ipynb` (Jupyter/Kaggle notebook)
- `examples/quickstart_analysis.py` (zero-dependency Python analysis script)

```python
from datasets import load_dataset
ds = load_dataset("bitemporal/us-municipal-permit-portals-benchmark", split="train")
df = ds.to_pandas()
print(df.shape)
```

## Column Dictionary

| Column | Arrow Type | Description |
| :--- | :--- | :--- |
| `jurisdiction_id` | `string` | Canonical city/county identifier slug. |
| `city` | `string` | Municipality or county display name. |
| `state_code` | `string` | Two-letter US state or DC postal code. |
| `state_name` | `string` | Full US state or District of Columbia name. |
| `est_population` | `int64` | Reference US Census metro/city population estimate. |
| `portal_platform` | `string` | Civic software vendor key (energov, arcgis, socrata, accela, ckan, ods, carto). |
| `upstream_protocol` | `string` | Human-readable upstream civic portal API protocol. |
| `portal_host` | `string` | Official municipal portal domain hostname. |
| `supports_parcel_id` | `bool` | True when city feed exposes tax assessor parcel/APN identifier. |
| `supports_valuation` | `bool` | True when city feed exposes project estimated dollar valuation. |
| `supports_contractor` | `bool` | True when city feed exposes commercial contractor business name. |
| `supports_coordinates` | `bool` | True when city feed exposes WGS84 latitude/longitude centroids. |
| `supports_cycle_days` | `bool` | True when both applied_date and issued_date enable cycle-time calculation. |
| `has_council_legistar_feed` | `bool` | True when Granicus Legistar zoning/council agendas are linked. |
| `schema_completeness_score` | `int64` | Count of supported analytical fields out of 5 (0 to 5). |
| `munimcp_city_url` | `string` | Canonical MuniMCP live API and search page URL for this city. |
| `munimcp_state_url` | `string` | Canonical MuniMCP state directory URL. |

## Scope, Methodology & Full Platform

This public research dataset intentionally publishes **city-level infrastructure metadata only**. Live permit records, daily contractor alerts, property history search, normalized parser adapters, and REST/MCP API access remain live at [munimcp.com](https://munimcp.com/docs).

## Citation (BibTeX)

```bibtex
@dataset{us_municipal_permit_portals_benchmark_2026,
  author = {MuniMCP Research},
  title = {US Municipal Building Permit Portals: Vendor Lock-In & Schema Coverage Across 200 Cities},
  year = {2026},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24826467},
  url = {https://doi.org/10.5281/zenodo.24826467}
}
```

## License

Released under **CC-BY-4.0** by **[MuniMCP](https://munimcp.com)**.
