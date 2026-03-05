---
inclusion: always
---

# Technology Stack

## Language & Runtime

- Python 3.x (primary language for all analysis scripts)

## Core Libraries

### Scientific Computing
- `numpy` - Numerical operations, array processing
- `scipy` - Signal processing (FFT, Welch periodogram, spectral analysis)
- `matplotlib` - Visualization and plotting

### Data Processing
- `csv` - Reading GeoCSV format seismic data
- `pathlib` - File system operations
- `json` - Data serialization for predictions
- `requests` - HTTP requests for USGS earthquake feeds

### Specialized
- `obspy` - Seismic data processing (miniSEED format) - mentioned but not yet implemented
- `dataclasses` - Structured data models for predictions

## Data Formats

- **GeoCSV**: Apollo PSE lunar seismic data, Mars InSight data
- **SACA**: Sumatra 2004 seismic waveforms
- **miniSEED**: Standard seismic data format (future use)
- **JSON**: Prediction storage and serialization
- **CSV**: Earthquake catalogs, orbital elements

## Data Sources

- USGS GeoJSON earthquake feed (real-time monitoring)
- NASA PDS (Planetary Data System) - InSight SEIS archive
- IRIS DMC (Incorporated Research Institutions for Seismology)
- Apollo PSE continuous waveform data

## Common Commands

### Running Analysis Scripts

```bash
# Analyze Apollo lunar seismic data
python scripts/planetary/analyze_apollo_moonquakes.py

# Analyze Mars InSight data
python scripts/planetary/analyze_mars_insight.py

# Analyze specific Mars event (S1000a)
python scripts/planetary/analyze_s1000a_waveforms.py

# Batch process Mars events
python scripts/planetary/batch_analyze_marsquakes.py

# Analyze Sumatra 2004 earthquake
python scripts/earth/analyze_sumatra_2004.py

# Analyze Tohoku GPS data
python scripts/earth/analyze_tohoku_gps.py

# Predict Tohoku decoupling
python scripts/earth/predict_tohoku_decoupling.py

# Frequency-mass scaling validation
python scripts/validation/frequency_mass_scaling.py
```

### Real-time Earthquake Monitoring

```bash
# Test mode - check recent earthquakes
python scripts/validation/earthquake_predictor_realtime.py --mode test --min-magnitude 7.0

# Monitor mode - continuous real-time monitoring
python scripts/validation/earthquake_predictor_realtime.py --mode monitor --min-magnitude 7.0 --output-dir predictions
```

## Output Structure

- `outputs/visualizations/` - Generated plots and figures
  - `lunar/` - Apollo moonquake analysis plots
  - `mars/` - Mars InSight analysis plots
- `predictions/` - Timestamped earthquake predictions (JSON format)
- PNG files with spectral analysis results

## Development Conventions

- Scripts are standalone executables with `if __name__ == '__main__':` blocks
- Extensive docstrings explaining scientific methodology
- Print statements for progress tracking and result reporting
- Output files include metadata (station, sample rate, duration)
- Predictions documented with timestamps before data analysis
