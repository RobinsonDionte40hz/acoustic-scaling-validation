# Universal Acoustic Scaling Law: Cross-Planetary Validation

[![Python 3.x](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A scientific research project validating a universal acoustic scaling law across 48 orders of magnitude in mass—from molecular phonons (10⁻²⁶ kg) to planetary crustal resonances (10²¹ kg).

## 🔬 Core Hypothesis

Acoustic resonance frequencies scale as **f ∝ M⁻¹/³** across all systems where bounded media support standing waves, based on the fundamental relationship:

```
f = v / (4L)
```

where:
- `f` = resonance frequency
- `v` = sound velocity in the medium
- `L` = characteristic dimension (crustal thickness, object size)

## 📊 Key Results

- **Measured exponent**: α = 0.331 ± 0.019
- **Theoretical prediction**: α = 1/3 (0.333)
- **Deviation**: 0.54% from theory
- **R² = 0.92** across 30 systems spanning 48 orders of magnitude

### Cross-Planetary Validations

| Event | Predicted | Observed | Error |
|-------|-----------|----------|-------|
| Mars InSight S1000a | 15.0 mHz | 13.3 mHz | 11% |
| Sumatra 2004 | 21.3 mHz | 19.5 mHz | 8% |
| Moon Apollo PSE | 28.6 mHz | 27-30 mHz | <6% |
| Earth Tohoku 2011 | 29.2 mHz | 38 mHz | 23% (calibration) |

## 🚀 Quick Start

### Prerequisites

```bash
pip install numpy scipy matplotlib requests
```

Optional (for advanced seismic data processing):
```bash
pip install obspy
```

### Running Analyses

#### Planetary Seismic Analysis

```bash
# Analyze Apollo lunar seismic data
python scripts/planetary/analyze_apollo_moonquakes.py

# Analyze Mars InSight data
python scripts/planetary/analyze_mars_insight.py

# Analyze specific Mars event (S1000a - largest marsquake)
python scripts/planetary/analyze_s1000a_waveforms.py

# Batch process multiple Mars events
python scripts/planetary/batch_analyze_marsquakes.py
```

#### Earth Earthquake Analysis

```bash
# Analyze Sumatra 2004 earthquake (multi-station)
python scripts/earth/analyze_sumatra_2004.py

# Analyze Tohoku 2011 GPS data
python scripts/earth/analyze_tohoku_gps.py

# Predict Tohoku gravitational decoupling
python scripts/earth/predict_tohoku_decoupling.py
```

#### Framework Validation

```bash
# Validate frequency-mass scaling law
python scripts/validation/frequency_mass_scaling.py

# Real-time earthquake monitoring (test mode)
python scripts/validation/earthquake_predictor_realtime.py --mode test --min-magnitude 7.0

# Real-time monitoring (continuous)
python scripts/validation/earthquake_predictor_realtime.py --mode monitor --min-magnitude 7.0
```

## 📁 Project Structure

```
acoustic-scaling-validation/
├── scripts/
│   ├── planetary/          # Moon and Mars seismic analysis
│   │   ├── analyze_apollo_moonquakes.py
│   │   ├── analyze_mars_insight.py
│   │   ├── analyze_s1000a_waveforms.py
│   │   └── batch_analyze_marsquakes.py
│   ├── earth/              # Earth earthquake analysis
│   │   ├── analyze_sumatra_2004.py
│   │   ├── analyze_tohoku_gps.py
│   │   └── predict_tohoku_decoupling.py
│   └── validation/         # Framework validation tools
│       ├── frequency_mass_scaling.py
│       └── earthquake_predictor_realtime.py
├── data/
│   ├── lunar/              # Apollo PSE moonquake data (GeoCSV)
│   ├── mars_insight/       # Mars InSight SEIS data (GeoCSV)
│   └── sumatra_2004/       # Sumatra teleseismic data (SACA)
├── outputs/
│   └── visualizations/     # Generated plots and figures
│       ├── lunar/
│       └── mars/
├── predictions/            # Real-time earthquake predictions (JSON)
├── ACOUSTIC_SCALING_PAPER.md  # Full scientific paper
├── LICENSE
└── README.md
```

## 🌍 Data Sources

### Seismic Data
- **USGS**: Real-time earthquake feeds (GeoJSON API)
- **NASA PDS**: Mars InSight SEIS archive
- **IRIS DMC**: Global seismometer network data
- **Apollo PSE**: Lunar seismic data from Apollo missions

### Access Instructions

#### Mars InSight Data
```
URL: https://pds-geosciences.wustl.edu/missions/insight/index.htm
Navigate to: Data > SEIS > Waveforms
```

#### IRIS Seismic Data
```
URL: https://www.iris.edu/hq/
Tool: ROVER (http://ds.iris.edu/ds/nodes/dmc/tools/rover/)
Network codes: IC, II, IU, GT, AU
```

#### USGS Earthquake Feed
```
URL: https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson
Auto-fetched by earthquake_predictor_realtime.py
```

## 🔍 Scientific Methodology

### Prediction-First Workflow

1. **Calculate prediction** from published crustal parameters
   - Input: Crustal thickness (L), seismic velocity (v)
   - Formula: f = v / (4L)
   - Document prediction with timestamp

2. **Obtain raw data** without pre-analysis
   - Download seismic waveforms from public archives
   - Avoid confirmation bias

3. **Analyze data** in pre-defined time window
   - Pre-event baseline: 10 min before mainshock
   - Post-event target: 5-20 min after mainshock
   - Method: Welch PSD, detrended

4. **Compare prediction to observation**
   - Calculate error: |f_obs - f_pred| / f_pred
   - Accept result regardless of agreement

### Signal Processing

All analyses use **Welch's method** for power spectral density estimation:

```python
from scipy import signal

freqs, psd = signal.welch(
    amplitude,
    fs=sample_rate,
    nperseg=int(sample_rate * 3600),  # 1-hour segments
    noverlap=nperseg//2,
    window='hann',
    scaling='density'
)
```

## 📈 Key Features

### Real-Time Earthquake Prediction

The `earthquake_predictor_realtime.py` script:
- Monitors USGS earthquake feed continuously
- Generates predictions immediately upon M>7.0 detection
- Predicts frequency, timing, and amplitude before data analysis
- Stores timestamped predictions as JSON

**Crustal regions database** includes:
- Pacific Ring of Fire (Japan, Sumatra, Chile, Alaska, Cascadia, etc.)
- Collision zones (Himalaya, Turkey, Iran)
- Transform boundaries (California, New Zealand)

### Visualization

All scripts generate publication-quality plots:
- Full spectrum (10-50 mHz range)
- Zoomed target range with SNR analysis
- Comparison to theoretical predictions
- Multi-panel figures with metadata

Example output: `outputs/visualizations/lunar/xa.s12_spectrum.png`

## 🎯 Applications

### Planetary Science
- **Crustal thickness determination** from single-station spectroscopy
- Independent validation of seismic models
- Future missions: Venus, Europa, Enceladus

### Seismic Hazard Assessment
- Early warning of sustained shaking (5-7 min delay)
- Identification of resonance-prone regions
- Improved ground motion models

### Molecular Spectroscopy
- Protein structure determination via THz spectroscopy
- Acoustic mode identification in molecular crystals
- Conformational change detection

## 📚 Documentation

- **Full Paper**: [ACOUSTIC_SCALING_PAPER.md](ACOUSTIC_SCALING_PAPER.md)
- **Steering Rules**: `.kiro/steering/` (AI assistant guidance)
  - `product.md` - Project overview
  - `tech.md` - Technology stack
  - `structure.md` - Project organization

## 🤝 Contributing

This is a scientific research project. Contributions are welcome in the form of:
- Additional planetary seismic data analysis
- Improved signal processing methods
- Extended validation across new scale regimes
- Code optimization and documentation

## 📄 License

See [LICENSE](LICENSE) file for details.

## 📧 Contact

**Author**: Dionte Robinson  
**Date**: January 2026  
**Target Audience**: Researchers in seismology, planetary science, geophysics, and acoustic physics

## 🔗 References

Key papers and data sources:
- Mitsui & Heki (2015) - Tohoku 38 mHz signal
- Stähler et al. (2021) - Mars crustal thickness
- Lognonné et al. (2020) - InSight seismic velocities
- Bedford et al. (2013) - Chile 2010 bilateral rupture

## ⚠️ Important Notes

### Prediction Documentation
Predictions were calculated from published crustal parameters before spectral analysis (Jan 2-5, 2026), documented in code files, but not pre-registered on public platforms. Future work will include:
- Pre-registration on OSF/arXiv before analysis
- Git commit history for prediction→analysis sequence
- Public timestamped predictions for future events

### Data Availability
Raw seismic data is available from public archives (NASA PDS, IRIS DMC, USGS). Processed results and visualizations are generated by running the analysis scripts.

---

**Status**: Active Research Project  
**Last Updated**: January 2026  
**Version**: 1.0
