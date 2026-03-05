---
inclusion: always
---

# Project Structure

## Root Directory

The project is organized into logical subdirectories for better maintainability. Analysis scripts are grouped by category in the `scripts/` directory.

## Scripts Directory (`scripts/`)

### Planetary Seismic Analysis (`scripts/planetary/`)
- `analyze_apollo_moonquakes.py` - Apollo PSE lunar seismic data analysis for crustal resonance
- `analyze_mars_insight.py` - Mars InSight seismic event analysis and prediction framework
- `analyze_s1000a_waveforms.py` - Detailed analysis of Mars S1000a event (largest recorded marsquake)
- `batch_analyze_marsquakes.py` - Batch processing of multiple Mars seismic events

### Earth Earthquake Analysis (`scripts/earth/`)
- `analyze_sumatra_2004.py` - Multi-station analysis of 2004 Sumatra earthquake
- `analyze_tohoku_gps.py` - Tohoku 2011 GPS data analysis for crustal resonance
- `predict_tohoku_decoupling.py` - Gravitational decoupling prediction for Tohoku event

### Framework Validation (`scripts/validation/`)
- `frequency_mass_scaling.py` - Validates f ∝ M^(-1/3) scaling law across 15 orders of magnitude
- `earthquake_predictor_realtime.py` - Real-time earthquake monitoring and prediction system

## Data Directory (`data/`)

Organized by planetary body and mission:

- `data/lunar/` - Apollo PSE moonquake data (GeoCSV format)
  - Files: `xa.s11.00.mhz.*.csv`, `xa.s12.00.mhz.*.csv`
  
- `data/mars_insight/` - Mars InSight SEIS data (GeoCSV format)
  - Files: `xb.elyse.02.bh[uvw].*.csv` (three-component seismometer data)
  
- `data/sumatra_2004/` - Sumatra earthquake teleseismic data (SACA format)
  - 20+ broadband seismometer stations from IRIS network
  - Naming: `{network}.{station}.{location}.{channel}.M.{date}.{time}.SACA`

- Root-level data files:
  - `collection_data_seed_inventory.csv` - Seismic data inventory
  - `jupiter_orbital_elements_2024_2025.csv` - Orbital mechanics data
  - `urn-nasa-pds-apollo_seismic_event_catalog.md5` - Apollo catalog checksum

## Output Directory (`outputs/`)

Generated during analysis runs (created automatically):

- `outputs/visualizations/` - Plots and figures
  - `lunar/` - Apollo moonquake spectral plots
  - `mars/` - Mars InSight spectral plots
  - Root level: Cross-planetary comparison plots

## Predictions Directory (`predictions/`)

Created by real-time monitoring system:

- Timestamped JSON files with earthquake predictions
- Format: `prediction_{event_id}_{timestamp}.json`
- Contains: frequency predictions, timing, amplitude, crustal parameters

## Documentation

- `ACOUSTIC_SCALING_PAPER.md` - Main scientific paper documenting the universal scaling law
- `LICENSE` - Project license

## Configuration (`kiro/`)

- `.kiro/steering/` - AI assistant steering rules
  - `product.md` - Project overview and goals
  - `tech.md` - Technology stack and commands
  - `structure.md` - This file

## Naming Conventions

### Seismic Data Files
- **Apollo**: `xa.{station}.{location}.{channel}.{year}.{day}.{sequence}.{quality}.csv`
- **Mars InSight**: `xb.elyse.{location}.{channel}.{year}.{day}.{sequence}.{quality}.csv`
- **IRIS/SACA**: `{network}.{station}.{location}.{channel}.M.{year}.{day}.{time}.SACA`

### Analysis Scripts
- Pattern: `analyze_{event/body}_{detail}.py`
- Examples: `analyze_apollo_moonquakes.py`, `analyze_mars_insight.py`

### Output Files
- Plots: `{source}_{analysis_type}.png`
- Example: `mars_earth_frequency_prediction.png`

## Key Architectural Patterns

1. **Standalone scripts** - Each analysis is self-contained with its own main block
2. **Prediction-first workflow** - Predictions calculated from crustal parameters before spectral analysis
3. **Extensive documentation** - Docstrings explain scientific methodology and framework predictions
4. **Metadata preservation** - All outputs include station info, sample rates, timestamps
5. **Reproducibility** - Scripts document exact parameters used for predictions
6. **Visualization** - Every analysis generates publication-quality plots with annotations

## Data Flow

```
Raw Data (data/) 
  → Analysis Script (scripts/)
    → Spectral Processing (scipy.signal.welch)
      → Frequency Detection
        → Comparison to Prediction
          → Visualization (outputs/visualizations/)
            → Results Summary (console output)
```

## Adding New Analyses

When adding new planetary body or earthquake analysis:

1. Create script in appropriate `scripts/` subdirectory:
   - `scripts/planetary/` for Moon, Mars, or other planetary bodies
   - `scripts/earth/` for Earth earthquake analysis
   - `scripts/validation/` for framework validation tools
2. Store raw data in `data/{body}/` subdirectory
3. Define prediction constants at top of script (before analysis functions)
4. Output visualizations to `outputs/visualizations/{body}/`
5. Follow existing pattern: read data → predict → analyze → compare → visualize

## Running Scripts

All scripts can be run from the project root:

```bash
# Planetary analysis
python scripts/planetary/analyze_apollo_moonquakes.py
python scripts/planetary/analyze_mars_insight.py

# Earth analysis
python scripts/earth/analyze_sumatra_2004.py
python scripts/earth/analyze_tohoku_gps.py

# Validation
python scripts/validation/frequency_mass_scaling.py
python scripts/validation/earthquake_predictor_realtime.py --mode test
```
