# DataMedic

An intelligent dataset diagnostics tool designed to identify data quality issues and recommend appropriate preprocessing strategies.

## Current Features

- Multi-format dataset ingestion (CSV, JSON and Excel)
- File and DataFrame validation
- Exception handling
- Centralized application logging
- Automated unit testing

## Tech Stack

- Python
- Pandas
- NumPy
- OpenPyXL
- Pytest

## Installation

```bash
git clone https://github.com/jasbir012/DataMedic.git
cd DataMedic
python -m venv .venv
```

Activate the virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Place a supported dataset inside `data/raw/` and update its file path in `main.py`.

```bash
python main.py
```

## Testing

```bash
python -m pytest -v
```

## Roadmap

- [x] Project architecture
- [x] Dataset ingestion
- [x] Dataset validation
- [x] Logging and unit testing
- [ ] Automated data profiling
- [ ] Data quality scoring
- [ ] Statistical anomaly detection
- [ ] Machine learning-based recommendations
- [ ] Interactive dashboard

## Project Status

Under active development.