"""
Spike Detection Algorithm — Phase 1 Implementation

A hybrid multi-signal approach combining:
- Rate-of-Change (RoC)
- Absolute Threshold (hyperglycemia)
- Baseline Deviation

Author: ML Engineer
Created: 2026-03-17
Status: Phase 1 Implementation
"""

import numpy as np
from dataclasses import dataclass
from typing import List, Dict, Tuple, Optional
from datetime import datetime, timedelta


@dataclass
class SpikeEvent:
    """Represents a detected glucose spike."""
    start_idx: int
    peak_idx: int
    end_idx: int
    start_time: datetime
    peak_time: datetime
    end_time: datetime
    peak_value: float
    baseline_value: float
    rise_amount: float
    rise_duration_min: float
    confidence: float
    signals: Dict[str, bool]


class SpikeDetector:
    """
    Detects glucose spikes in CGM data using hybrid multi-signal approach.
    
    Parameters:
        min_roc_threshold (float): Min rate-of-change in mg/dL per 5 min
        sustained_duration_readings (int): Number of readings to confirm sustained elevation
        roc_window (int): Number of readings for RoC calculation
        baseline_window (int): Number of readings for baseline calculation
        baseline_percentile (float): Percentile for baseline (0-100)
        min_deviation (float): Min deviation from baseline to flag
        hyperglycemia_threshold (float): Glucose level considered hyperglycemic (mg/dL)
        confidence_threshold (float): Min confidence (0-1) to report spike
        max_realistic_roc (float): Max physiologically realistic RoC (mg/dL per 5 min)
        min_history (int): Minimum readings before algorithm is active
    """
    
    def __init__(
        self,
        min_roc_threshold: float = 5.0,
        sustained_duration_readings: int = 3,
        roc_window: int = 5,
        baseline_window: int = 12,
        baseline_percentile: float = 50,
        min_deviation: float = 10,
        hyperglycemia_threshold: float = 140,
        confidence_threshold: float = 0.6,
        max_realistic_roc: float = 50,
        min_history: int = 6,
    ):
        self.min_roc_threshold = min_roc_threshold
        self.sustained_duration_readings = sustained_duration_readings
        self.roc_window = roc_window
        self.baseline_window = baseline_window
        self.baseline_percentile = baseline_percentile
        self.min_deviation = min_deviation
        self.hyperglycemia_threshold = hyperglycemia_threshold
        self.confidence_threshold = confidence_threshold
        self.max_realistic_roc = max_realistic_roc
        self.min_history = min_history
    
    def detect(
        self,
        glucose_readings: List[float],
        timestamps: List[datetime],
    ) -> List[SpikeEvent]:
        """
        Detect spikes in glucose readings.
        
        Args:
            glucose_readings: List of glucose values (mg/dL)
            timestamps: List of timestamps (datetime objects)
        
        Returns:
            List of SpikeEvent objects
        """
        if len(glucose_readings) < self.min_history:
            return []
        
        if len(glucose_readings) != len(timestamps):
            raise ValueError("glucose_readings and timestamps must have same length")
        
        spikes = []
        in_spike = False
        spike_start_idx = None
        sustained_count = 0
        
        for i in range(len(glucose_readings)):
            current_glucose = glucose_readings[i]
            
            # Detect sensor errors (unrealistic RoC)
            if i > 0:
                delta = current_glucose - glucose_readings[i - 1]
                if abs(delta) > self.max_realistic_roc:
                    # Flag sensor error, skip this reading
                    continue
            
            # Calculate signals
            roc_signal = self._calculate_roc_signal(glucose_readings, i)
            threshold_signal = current_glucose >= self.hyperglycemia_threshold
            baseline_signal = self._calculate_baseline_signal(glucose_readings, i)
            
            # Combined signal: (RoC AND deviation) OR absolute threshold
            combined_signal = (roc_signal and baseline_signal) or threshold_signal
            
            if combined_signal and not in_spike:
                # Spike starts
                in_spike = True
                spike_start_idx = i
                sustained_count = 1
            
            elif combined_signal and in_spike:
                # Spike continues
                sustained_count += 1
            
            elif not combined_signal and in_spike:
                # Spike candidate ends; confirm if sustained
                if sustained_count >= self.sustained_duration_readings:
                    spike_end_idx = i
                    spike_event = self._create_spike_event(
                        glucose_readings,
                        timestamps,
                        spike_start_idx,
                        spike_end_idx,
                        roc_signal,
                        threshold_signal,
                        baseline_signal,
                    )
                    if spike_event.confidence >= self.confidence_threshold:
                        spikes.append(spike_event)
                
                in_spike = False
                sustained_count = 0
        
        # Handle spike that extends to end of data
        if in_spike and sustained_count >= self.sustained_duration_readings:
            spike_event = self._create_spike_event(
                glucose_readings,
                timestamps,
                spike_start_idx,
                len(glucose_readings) - 1,
                roc_signal,
                threshold_signal,
                baseline_signal,
            )
            if spike_event.confidence >= self.confidence_threshold:
                spikes.append(spike_event)
        
        return spikes
    
    def _calculate_roc_signal(self, glucose_readings: List[float], idx: int) -> bool:
        """Calculate rate-of-change signal."""
        if idx < self.roc_window:
            return False
        
        historical_avg = np.mean(glucose_readings[idx - self.roc_window : idx])
        current_glucose = glucose_readings[idx]
        roc = current_glucose - historical_avg
        roc_per_interval = roc / self.roc_window
        
        return roc_per_interval >= self.min_roc_threshold
    
    def _calculate_baseline_signal(self, glucose_readings: List[float], idx: int) -> bool:
        """Calculate baseline deviation signal."""
        if idx < self.baseline_window:
            return False
        
        baseline = np.percentile(
            glucose_readings[idx - self.baseline_window : idx],
            self.baseline_percentile,
        )
        current_glucose = glucose_readings[idx]
        deviation = current_glucose - baseline
        
        return deviation >= self.min_deviation
    
    def _create_spike_event(
        self,
        glucose_readings: List[float],
        timestamps: List[datetime],
        start_idx: int,
        end_idx: int,
        roc_signal: bool,
        threshold_signal: bool,
        baseline_signal: bool,
    ) -> SpikeEvent:
        """Create a SpikeEvent from spike boundaries."""
        # Find peak
        peak_idx = start_idx + np.argmax(glucose_readings[start_idx : end_idx + 1])
        peak_value = glucose_readings[peak_idx]
        baseline_value = glucose_readings[start_idx]
        
        # Compute confidence
        confidence = self._compute_confidence(
            glucose_readings, start_idx, peak_idx, end_idx
        )
        
        rise_duration = (timestamps[peak_idx] - timestamps[start_idx]).total_seconds() / 60
        
        return SpikeEvent(
            start_idx=start_idx,
            peak_idx=peak_idx,
            end_idx=end_idx,
            start_time=timestamps[start_idx],
            peak_time=timestamps[peak_idx],
            end_time=timestamps[end_idx],
            peak_value=peak_value,
            baseline_value=baseline_value,
            rise_amount=peak_value - baseline_value,
            rise_duration_min=rise_duration,
            confidence=confidence,
            signals={
                'roc_signal': roc_signal,
                'threshold_signal': threshold_signal,
                'baseline_signal': baseline_signal,
            },
        )
    
    def _compute_confidence(
        self, glucose_readings: List[float], start_idx: int, peak_idx: int, end_idx: int
    ) -> float:
        """Compute confidence score (0-1) for detected spike."""
        peak_value = glucose_readings[peak_idx]
        baseline_value = glucose_readings[start_idx]
        rise = peak_value - baseline_value
        
        # Component 1: Rise magnitude (40% weight)
        # 70 mg/dL = 50% confidence, 150 mg/dL = 100%
        rise_confidence = min(1.0, rise / 150.0)
        
        # Component 2: Sustained elevation (30% weight)
        above_baseline = sum(
            1 for g in glucose_readings[start_idx : end_idx + 1] if g > baseline_value
        )
        sustain_confidence = above_baseline / max(1, end_idx - start_idx + 1)
        
        # Component 3: Peak clarity (30% weight)
        peak_window = glucose_readings[
            max(start_idx, peak_idx - 2) : min(len(glucose_readings), peak_idx + 3)
        ]
        peak_variance = np.var(peak_window)
        peak_confidence = 1.0 - min(1.0, peak_variance / 200.0)
        
        # Weighted average
        confidence = (
            0.4 * rise_confidence + 0.3 * sustain_confidence + 0.3 * peak_confidence
        )
        
        return float(confidence)


# Utility functions for testing and visualization

def generate_synthetic_cgm_data(
    duration_hours: int = 24,
    interval_minutes: int = 5,
    base_glucose: float = 100,
    spikes: Optional[List[Dict]] = None,
) -> Tuple[List[float], List[datetime]]:
    """
    Generate synthetic CGM data with optional injected spikes.
    
    Args:
        duration_hours: Total duration in hours
        interval_minutes: Interval between readings
        base_glucose: Baseline glucose level (mg/dL)
        spikes: List of spike definitions:
            {
                'time_hours': float,  # Time spike should occur
                'rise_amount': float,  # Peak rise from baseline (mg/dL)
                'duration_min': float,  # Duration of spike (minutes)
            }
    
    Returns:
        Tuple of (glucose_readings, timestamps)
    """
    num_readings = int((duration_hours * 60) / interval_minutes)
    base_time = datetime.now() - timedelta(hours=duration_hours)
    
    timestamps = [
        base_time + timedelta(minutes=interval_minutes * i)
        for i in range(num_readings)
    ]
    
    # Start with base glucose + small noise
    glucose_readings = [base_glucose + np.random.normal(0, 2) for _ in range(num_readings)]
    
    # Inject spikes
    if spikes:
        for spike_def in spikes:
            spike_time_hours = spike_def['time_hours']
            rise_amount = spike_def['rise_amount']
            duration_min = spike_def['duration_min']
            
            spike_start_idx = int((spike_time_hours * 60) / interval_minutes)
            spike_duration_readings = int(duration_min / interval_minutes)
            
            # Smooth rise and fall (triangular spike)
            for i in range(spike_duration_readings):
                progress = i / spike_duration_readings
                if progress < 0.5:
                    # Rise phase
                    amplitude = rise_amount * (progress * 2)
                else:
                    # Fall phase
                    amplitude = rise_amount * ((1 - progress) * 2)
                
                if spike_start_idx + i < num_readings:
                    glucose_readings[spike_start_idx + i] += amplitude
    
    return glucose_readings, timestamps


def evaluate_detector(
    detector: SpikeDetector,
    glucose_readings: List[float],
    timestamps: List[datetime],
    ground_truth_spikes: Optional[List[Dict]] = None,
) -> Dict:
    """
    Evaluate detector performance on synthetic data.
    
    Args:
        detector: SpikeDetector instance
        glucose_readings: Glucose values
        timestamps: Timestamps
        ground_truth_spikes: List of ground truth spikes:
            {
                'start_idx': int,
                'peak_idx': int,
                'end_idx': int,
            }
    
    Returns:
        Dict with metrics (sensitivity, specificity, F1, etc.)
    """
    detected_spikes = detector.detect(glucose_readings, timestamps)
    
    if not ground_truth_spikes:
        return {
            'num_detected': len(detected_spikes),
            'detections': [
                {
                    'peak_time': s.peak_time,
                    'peak_value': s.peak_value,
                    'rise_amount': s.rise_amount,
                    'confidence': s.confidence,
                }
                for s in detected_spikes
            ],
        }
    
    # Match detections to ground truth (within ±3 readings tolerance)
    tolerance = 3
    matched = set()
    tp = 0
    
    for detection in detected_spikes:
        for gt_idx, gt_spike in enumerate(ground_truth_spikes):
            if gt_idx in matched:
                continue
            if abs(detection.peak_idx - gt_spike['peak_idx']) <= tolerance:
                tp += 1
                matched.add(gt_idx)
                break
    
    fp = len(detected_spikes) - tp
    fn = len(ground_truth_spikes) - tp
    
    sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
    specificity = (len(glucose_readings) - fp) / len(glucose_readings)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    f1 = (
        2 * (precision * sensitivity) / (precision + sensitivity)
        if (precision + sensitivity) > 0
        else 0
    )
    
    return {
        'num_detected': len(detected_spikes),
        'true_positives': tp,
        'false_positives': fp,
        'false_negatives': fn,
        'sensitivity': sensitivity,
        'specificity': specificity,
        'precision': precision,
        'f1_score': f1,
    }
