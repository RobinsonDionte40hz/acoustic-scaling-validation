"""
REAL-TIME EARTHQUAKE CRUSTAL RESONANCE PREDICTION SYSTEM

THE ULTIMATE TEST: Make blind predictions for future earthquakes

This system:
1. Monitors USGS earthquake feed in real-time
2. When M>7.0 earthquake detected, generates IMMEDIATE prediction
3. Predicts crustal resonance frequency, timing, and amplitude
4. Stores prediction BEFORE any data analysis
5. Later validates against GPS/seismic data

If this works consistently, it's game over for conventional physics.
No standard model predicts 5-7 minute delayed, frequency-specific signals.

Author: Dionte Robinson
Date: January 2026
"""

import numpy as np
import json
import requests
from datetime import datetime, timedelta
from pathlib import Path
import time
from dataclasses import dataclass, asdict
from typing import Dict, List, Optional, Tuple
import matplotlib.pyplot as plt

# ============================================================================
# CRUSTAL PARAMETERS DATABASE
# All major seismic zones pre-calculated
# ============================================================================

CRUSTAL_REGIONS = {
    # PACIFIC RING OF FIRE
    "Japan_Northeast": {
        "name": "NE Japan (Tohoku region)",
        "thickness_km": 30,
        "shear_velocity_ms": 3500,
        "density": 2700,
        "q_factor": 150,
        "lat_range": (35, 42),
        "lon_range": (138, 145),
    },
    "Japan_Southwest": {
        "name": "SW Japan (Nankai Trough)",
        "thickness_km": 32,
        "shear_velocity_ms": 3400,
        "density": 2700,
        "q_factor": 140,
        "lat_range": (30, 35),
        "lon_range": (130, 138),
    },
    "Sumatra": {
        "name": "Sumatra-Andaman",
        "thickness_km": 37.5,
        "shear_velocity_ms": 3200,
        "density": 2750,
        "q_factor": 130,
        "lat_range": (-5, 15),
        "lon_range": (92, 100),
    },
    "Chile": {
        "name": "Chilean subduction zone",
        "thickness_km": 35,
        "shear_velocity_ms": 3300,
        "density": 2800,
        "q_factor": 140,
        "lat_range": (-45, -17),
        "lon_range": (-75, -69),
    },
    "Alaska": {
        "name": "Alaska subduction zone",
        "thickness_km": 33,
        "shear_velocity_ms": 3400,
        "density": 2700,
        "q_factor": 145,
        "lat_range": (54, 62),
        "lon_range": (-165, -148),
    },
    "Cascadia": {
        "name": "Cascadia subduction zone",
        "thickness_km": 34,
        "shear_velocity_ms": 3350,
        "density": 2750,
        "q_factor": 145,
        "lat_range": (40, 50),
        "lon_range": (-128, -122),
    },
    "Kamchatka": {
        "name": "Kamchatka subduction zone",
        "thickness_km": 32,
        "shear_velocity_ms": 3450,
        "density": 2700,
        "q_factor": 150,
        "lat_range": (50, 60),
        "lon_range": (155, 165),
    },
    "Tonga": {
        "name": "Tonga-Kermadec subduction zone",
        "thickness_km": 28,
        "shear_velocity_ms": 3500,
        "density": 2650,
        "q_factor": 155,
        "lat_range": (-35, -15),
        "lon_range": (-180, -172),
    },
    "Peru": {
        "name": "Peru-Ecuador subduction zone",
        "thickness_km": 36,
        "shear_velocity_ms": 3250,
        "density": 2800,
        "q_factor": 135,
        "lat_range": (-18, 2),
        "lon_range": (-82, -75),
    },
    "Mexico": {
        "name": "Mexican subduction zone",
        "thickness_km": 34,
        "shear_velocity_ms": 3300,
        "density": 2750,
        "q_factor": 140,
        "lat_range": (14, 20),
        "lon_range": (-108, -92),
    },
    
    # COLLISION ZONES
    "Himalaya": {
        "name": "Himalayan collision zone",
        "thickness_km": 45,
        "shear_velocity_ms": 3100,
        "density": 2850,
        "q_factor": 120,
        "lat_range": (25, 35),
        "lon_range": (70, 95),
    },
    "Turkey": {
        "name": "Anatolian Fault",
        "thickness_km": 35,
        "shear_velocity_ms": 3250,
        "density": 2750,
        "q_factor": 135,
        "lat_range": (37, 42),
        "lon_range": (26, 44),
    },
    "Iran": {
        "name": "Zagros Mountains",
        "thickness_km": 40,
        "shear_velocity_ms": 3150,
        "density": 2800,
        "q_factor": 125,
        "lat_range": (25, 38),
        "lon_range": (44, 63),
    },
    
    # TRANSFORM BOUNDARIES
    "California": {
        "name": "San Andreas Fault system",
        "thickness_km": 31,
        "shear_velocity_ms": 3400,
        "density": 2700,
        "q_factor": 145,
        "lat_range": (32, 40),
        "lon_range": (-125, -115),
    },
    "New_Zealand": {
        "name": "Alpine Fault",
        "thickness_km": 29,
        "shear_velocity_ms": 3450,
        "density": 2650,
        "q_factor": 150,
        "lat_range": (-47, -37),
        "lon_range": (165, 178),
    },
}


@dataclass
class EarthquakeEvent:
    """Earthquake from USGS feed"""
    event_id: str
    time_utc: datetime
    latitude: float
    longitude: float
    magnitude: float
    depth_km: float
    location: str
    usgs_url: str


@dataclass
class CrustalResonancePrediction:
    """Framework prediction - STORED BEFORE DATA ANALYSIS"""
    earthquake_id: str
    prediction_time_utc: datetime
    earthquake_time_utc: datetime
    earthquake_magnitude: float
    earthquake_location: str
    region_name: str
    
    # CRUSTAL PARAMETERS
    crustal_thickness_km: float
    shear_velocity_ms: float
    density_kg_m3: float
    q_factor: float
    
    # FREQUENCY PREDICTION
    predicted_freq_mhz: float
    freq_uncertainty_mhz: float
    freq_range_min_mhz: float
    freq_range_max_mhz: float
    
    # TIMING PREDICTION
    onset_time_minutes: float
    onset_uncertainty_minutes: float
    duration_minutes: float
    
    # AMPLITUDE PREDICTION
    expected_decoupling_percent: float
    expected_displacement_mm: float
    
    # SPATIAL PREDICTION
    detection_radius_km: float
    
    # PHYSICAL REASONING
    vibrational_energy_joules: float
    accumulated_energy_joules: float
    peak_decoupling_time_minutes: float
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON storage"""
        d = asdict(self)
        d['prediction_time_utc'] = self.prediction_time_utc.isoformat()
        d['earthquake_time_utc'] = self.earthquake_time_utc.isoformat()
        return d
    
    @classmethod
    def from_dict(cls, d: Dict):
        """Load from dictionary"""
        d['prediction_time_utc'] = datetime.fromisoformat(d['prediction_time_utc'])
        d['earthquake_time_utc'] = datetime.fromisoformat(d['earthquake_time_utc'])
        return cls(**d)


def calculate_crustal_resonance_frequency(
    thickness_km: float,
    shear_velocity_ms: float
) -> Tuple[float, float]:
    """
    Calculate expected crustal resonance frequency
    
    f = v_s / (4 * L)
    
    where L is crustal thickness (quarter-wavelength resonance)
    
    Returns:
        (frequency_mhz, uncertainty_mhz)
    """
    thickness_m = thickness_km * 1000
    
    # Fundamental frequency
    freq_hz = shear_velocity_ms / (4 * thickness_m)
    freq_mhz = freq_hz * 1000
    
    # Uncertainty from crustal parameter variations (±15% typical)
    uncertainty_mhz = freq_mhz * 0.15
    
    return freq_mhz, uncertainty_mhz


def estimate_accumulated_energy(
    magnitude: float,
    crustal_mass_kg: float,
    q_factor: float,
    duration_seconds: float = 150
) -> Tuple[float, float, float]:
    """
    Estimate vibrational energy accumulation
    
    Returns:
        (vibrational_energy, accumulated_energy, peak_time)
    """
    # Seismic energy from magnitude (Gutenberg-Richter)
    vibrational_energy = 10**(1.5 * magnitude + 4.8)  # Joules
    
    # Accumulation efficiency depends on Q-factor
    # Higher Q = more energy retained
    accumulation_efficiency = min(0.5, q_factor / 300)
    
    accumulated_energy = vibrational_energy * accumulation_efficiency
    
    # Peak accumulation time (5-7 minutes typical)
    # Larger earthquakes → longer accumulation
    peak_time_minutes = 5.0 + (magnitude - 7.0) * 0.5
    
    return vibrational_energy, accumulated_energy, peak_time_minutes


def estimate_decoupling_magnitude(
    accumulated_energy: float,
    crustal_mass_kg: float
) -> float:
    """
    Estimate gravitational decoupling percentage
    
    Based on energy-to-mass ratio
    """
    # Energy per unit mass
    specific_energy = accumulated_energy / crustal_mass_kg  # J/kg
    
    # Empirical scaling from Tohoku (rough estimate)
    # Tohoku: ~2e18 J / 4e18 kg = 0.5 J/kg → ~0.5% decoupling
    decoupling_percent = specific_energy * 1.0  # Rough linear scaling
    
    # Cap at physical limits (5% maximum from lab predictions)
    decoupling_percent = min(decoupling_percent, 5.0)
    
    return decoupling_percent


def identify_region(latitude: float, longitude: float) -> Optional[str]:
    """Identify which crustal region the earthquake is in"""
    for region_id, params in CRUSTAL_REGIONS.items():
        lat_range = params["lat_range"]
        lon_range = params["lon_range"]
        
        if (lat_range[0] <= latitude <= lat_range[1] and
            lon_range[0] <= longitude <= lon_range[1]):
            return region_id
    
    return None


def generate_prediction(earthquake: EarthquakeEvent) -> Optional[CrustalResonancePrediction]:
    """
    Generate crustal resonance prediction for earthquake
    
    This is THE KEY FUNCTION - prediction made BEFORE data analysis
    """
    # Identify region
    region_id = identify_region(earthquake.latitude, earthquake.longitude)
    
    if region_id is None:
        print(f"⚠️  Earthquake outside known regions: {earthquake.location}")
        return None
    
    region = CRUSTAL_REGIONS[region_id]
    
    # Extract crustal parameters
    thickness_km = region["thickness_km"]
    shear_velocity = region["shear_velocity_ms"]
    density = region["density"]
    q_factor = region["q_factor"]
    
    # Calculate frequency
    freq_mhz, freq_uncertainty = calculate_crustal_resonance_frequency(
        thickness_km, shear_velocity
    )
    
    # Estimate crustal mass affected
    # Assume circular region with radius = 100 km per magnitude unit
    affected_radius_km = 100 * (earthquake.magnitude - 6.0)
    affected_area_m2 = np.pi * (affected_radius_km * 1000)**2
    affected_volume_m3 = affected_area_m2 * (thickness_km * 1000)
    crustal_mass_kg = affected_volume_m3 * density
    
    # Estimate energy accumulation
    vib_energy, accum_energy, peak_time = estimate_accumulated_energy(
        earthquake.magnitude, crustal_mass_kg, q_factor
    )
    
    # Estimate decoupling magnitude
    decoupling_pct = estimate_decoupling_magnitude(accum_energy, crustal_mass_kg)
    
    # Expected displacement (rough estimate)
    # Displacement ∝ decoupling × crustal thickness
    displacement_mm = decoupling_pct * thickness_km * 0.1  # Very rough
    
    # Create prediction
    prediction = CrustalResonancePrediction(
        earthquake_id=earthquake.event_id,
        prediction_time_utc=datetime.utcnow(),
        earthquake_time_utc=earthquake.time_utc,
        earthquake_magnitude=earthquake.magnitude,
        earthquake_location=earthquake.location,
        region_name=region["name"],
        
        crustal_thickness_km=thickness_km,
        shear_velocity_ms=shear_velocity,
        density_kg_m3=density,
        q_factor=q_factor,
        
        predicted_freq_mhz=freq_mhz,
        freq_uncertainty_mhz=freq_uncertainty,
        freq_range_min_mhz=freq_mhz - freq_uncertainty,
        freq_range_max_mhz=freq_mhz + freq_uncertainty,
        
        onset_time_minutes=5.0,
        onset_uncertainty_minutes=2.0,
        duration_minutes=10.0,
        
        expected_decoupling_percent=decoupling_pct,
        expected_displacement_mm=displacement_mm,
        
        detection_radius_km=affected_radius_km,
        
        vibrational_energy_joules=vib_energy,
        accumulated_energy_joules=accum_energy,
        peak_decoupling_time_minutes=peak_time
    )
    
    return prediction


def fetch_recent_earthquakes(
    min_magnitude: float = 7.0,
    lookback_days: int = 1
) -> List[EarthquakeEvent]:
    """
    Fetch recent large earthquakes from USGS
    
    Returns earthquakes with M >= min_magnitude in last lookback_days
    """
    # USGS GeoJSON feed
    url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"❌ Error fetching USGS data: {e}")
        return []
    
    earthquakes = []
    
    for feature in data["features"]:
        props = feature["properties"]
        geom = feature["geometry"]
        
        mag = props.get("mag")
        if mag is None or mag < min_magnitude:
            continue
        
        # Parse earthquake
        event = EarthquakeEvent(
            event_id=feature["id"],
            time_utc=datetime.fromtimestamp(props["time"] / 1000),
            latitude=geom["coordinates"][1],
            longitude=geom["coordinates"][0],
            magnitude=mag,
            depth_km=geom["coordinates"][2],
            location=props.get("place", "Unknown"),
            usgs_url=props.get("url", "")
        )
        
        earthquakes.append(event)
    
    return earthquakes


def save_prediction(prediction: CrustalResonancePrediction, output_dir: Path):
    """Save prediction to JSON file with timestamp"""
    output_dir.mkdir(parents=True, exist_ok=True)
    
    filename = f"prediction_{prediction.earthquake_id}_{prediction.prediction_time_utc.strftime('%Y%m%d_%H%M%S')}.json"
    filepath = output_dir / filename
    
    with open(filepath, 'w') as f:
        json.dump(prediction.to_dict(), f, indent=2)
    
    print(f"💾 Prediction saved: {filepath}")


def print_prediction_summary(prediction: CrustalResonancePrediction):
    """Print prediction in human-readable format"""
    print("\n" + "="*80)
    print("🎯 CRUSTAL RESONANCE PREDICTION")
    print("="*80)
    print(f"\n📍 Earthquake:")
    print(f"   ID: {prediction.earthquake_id}")
    print(f"   Time: {prediction.earthquake_time_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print(f"   Location: {prediction.earthquake_location}")
    print(f"   Magnitude: M{prediction.earthquake_magnitude}")
    print(f"   Region: {prediction.region_name}")
    
    print(f"\n🌍 Crustal Parameters:")
    print(f"   Thickness: {prediction.crustal_thickness_km:.1f} km")
    print(f"   Shear velocity: {prediction.shear_velocity_ms:.0f} m/s")
    print(f"   Q-factor: {prediction.q_factor:.0f}")
    print(f"   Density: {prediction.density_kg_m3:.0f} kg/m³")
    
    print(f"\n📊 FREQUENCY PREDICTION:")
    print(f"   Expected: {prediction.predicted_freq_mhz:.2f} mHz")
    print(f"   Range: {prediction.freq_range_min_mhz:.2f} - {prediction.freq_range_max_mhz:.2f} mHz")
    print(f"   Uncertainty: ±{prediction.freq_uncertainty_mhz:.2f} mHz")
    
    print(f"\n⏱️  TIMING PREDICTION:")
    print(f"   Signal onset: {prediction.onset_time_minutes:.1f} ± {prediction.onset_uncertainty_minutes:.1f} minutes after mainshock")
    print(f"   Duration: {prediction.duration_minutes:.1f} minutes")
    print(f"   Peak coupling: {prediction.peak_decoupling_time_minutes:.1f} minutes")
    
    print(f"\n📈 AMPLITUDE PREDICTION:")
    print(f"   Expected decoupling: {prediction.expected_decoupling_percent:.2f}%")
    print(f"   Expected displacement: {prediction.expected_displacement_mm:.2f} mm")
    print(f"   Detection radius: {prediction.detection_radius_km:.0f} km")
    
    print(f"\n⚡ ENERGY ANALYSIS:")
    print(f"   Seismic energy: {prediction.vibrational_energy_joules:.2e} J")
    print(f"   Accumulated energy: {prediction.accumulated_energy_joules:.2e} J")
    
    print(f"\n⏰ Prediction generated: {prediction.prediction_time_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC")
    print("="*80)


def monitor_earthquakes(
    output_dir: Path,
    check_interval_seconds: int = 300,
    min_magnitude: float = 7.0
):
    """
    Continuously monitor USGS feed and generate predictions
    
    Args:
        output_dir: Where to save predictions
        check_interval_seconds: How often to check (default 5 minutes)
        min_magnitude: Minimum magnitude to track
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    seen_events = set()
    
    print("="*80)
    print("🌍 EARTHQUAKE MONITOR STARTED")
    print("="*80)
    print(f"Minimum magnitude: M{min_magnitude}")
    print(f"Check interval: {check_interval_seconds} seconds")
    print(f"Output directory: {output_dir}")
    print("Monitoring USGS feed...")
    print("="*80 + "\n")
    
    while True:
        try:
            # Fetch recent earthquakes
            earthquakes = fetch_recent_earthquakes(min_magnitude)
            
            for eq in earthquakes:
                if eq.event_id in seen_events:
                    continue
                
                # New earthquake!
                seen_events.add(eq.event_id)
                
                print(f"\n🚨 NEW EARTHQUAKE DETECTED!")
                print(f"   M{eq.magnitude} - {eq.location}")
                print(f"   {eq.time_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC")
                print(f"   Lat/Lon: {eq.latitude:.3f}, {eq.longitude:.3f}")
                
                # Generate prediction
                prediction = generate_prediction(eq)
                
                if prediction:
                    print_prediction_summary(prediction)
                    save_prediction(prediction, output_dir)
                    print("\n✅ Prediction complete and saved!")
                else:
                    print("\n⚠️  No prediction generated (region not in database)")
            
            # Wait before next check
            time.sleep(check_interval_seconds)
            
        except KeyboardInterrupt:
            print("\n\n🛑 Monitor stopped by user")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Retrying in 60 seconds...")
            time.sleep(60)


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Real-time earthquake crustal resonance prediction system"
    )
    parser.add_argument(
        "--mode",
        choices=["monitor", "test"],
        default="test",
        help="Mode: 'monitor' for real-time, 'test' for recent earthquakes"
    )
    parser.add_argument(
        "--min-magnitude",
        type=float,
        default=7.0,
        help="Minimum earthquake magnitude to track"
    )
    parser.add_argument(
        "--output-dir",
        type=str,
        default="predictions",
        help="Directory to save predictions"
    )
    
    args = parser.parse_args()
    output_dir = Path(__file__).parent / args.output_dir
    
    if args.mode == "monitor":
        # Real-time monitoring
        print("\n🌍 Starting real-time earthquake monitoring...")
        print("Press Ctrl+C to stop\n")
        monitor_earthquakes(output_dir, min_magnitude=args.min_magnitude)
    
    else:
        # Test mode - check recent earthquakes
        print("\n🔍 Checking for recent large earthquakes...")
        earthquakes = fetch_recent_earthquakes(args.min_magnitude)
        
        if not earthquakes:
            print(f"\n✅ No M{args.min_magnitude}+ earthquakes in last 24 hours")
            print("\n💡 TIP: Run with '--mode monitor' to watch in real-time")
        else:
            print(f"\n📋 Found {len(earthquakes)} earthquake(s):\n")
            
            for eq in earthquakes:
                print(f"  • M{eq.magnitude} - {eq.location}")
                print(f"    {eq.time_utc.strftime('%Y-%m-%d %H:%M:%S')} UTC")
                
                prediction = generate_prediction(eq)
                if prediction:
                    print_prediction_summary(prediction)
                    save_prediction(prediction, output_dir)
                else:
                    print("    ⚠️  Region not in database\n")
