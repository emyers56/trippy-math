"""
Audio Analysis Module for Music-Synchronized Animations
Analyzes frequency content of audio files, particularly bass/low-end frequencies
for synchronizing animation parameters (scale, rotation, color, etc.)
"""

import numpy as np
from scipy import signal
from scipy.io import wavfile
import librosa
import librosa.display
import time
import os


class AudioAnalyzer:
    """
    Analyzes audio files and extracts frequency information,
    especially for low-end frequencies (bass).
    """
    
    def __init__(self, audio_file_path):
        """
        Initialize analyzer with an audio file.
        
        Args:
            audio_file_path: Path to audio file (MP3, WAV, etc.)
        """
        self.audio_file = audio_file_path
        self.y, self.sr = librosa.load(audio_file_path)
        self.duration = librosa.get_duration(y=self.y, sr=self.sr)
        
        # Pre-compute spectral features
        self._compute_spectrogram()
        self._extract_bass_energy()
        self._extract_onset_strength()
        
    def _compute_spectrogram(self, n_fft=2048, hop_length=512):
        """Compute Short-Time Fourier Transform (STFT)"""
        self.stft = librosa.stft(self.y, n_fft=n_fft, hop_length=hop_length)
        self.magnitude = np.abs(self.stft)
        self.hop_length = hop_length
        self.n_fft = n_fft
        
    def _extract_bass_energy(self, low_freq=20, high_freq=200):
        """
        Extract bass energy (low-frequency components).
        Default range: 20-200 Hz (sub-bass to low-mid bass)
        
        Returns normalized bass energy over time
        """
        # Convert frequency range to bins
        low_bin = int(np.ceil(low_freq * self.n_fft / self.sr))
        high_bin = int(np.ceil(high_freq * self.n_fft / self.sr))
        
        # Sum magnitude across bass frequency range
        self.bass_energy = np.sum(self.magnitude[low_bin:high_bin, :], axis=0)
        
        # Normalize to 0-1 range
        max_energy = np.max(self.bass_energy) + 1e-6
        self.bass_energy_normalized = self.bass_energy / max_energy
        
        return self.bass_energy_normalized
    
    def _extract_onset_strength(self):
        """
        Extract onset strength (beat/percussion detection).
        Useful for triggering visual transitions on beats.
        """
        self.onset_env = librosa.onset.onset_strength(y=self.y, sr=self.sr)
        
        # Normalize to 0-1
        max_onset = np.max(self.onset_env) + 1e-6
        self.onset_env_normalized = self.onset_env / max_onset
        
        return self.onset_env_normalized
    
    def get_time_points(self):
        """Get time points corresponding to each frame"""
        frames = np.arange(len(self.bass_energy))
        time_points = librosa.frames_to_time(frames, sr=self.sr, hop_length=self.hop_length)
        return time_points
    
    def get_bass_at_time(self, time_seconds):
        """
        Get bass energy value at a specific time (0-1 normalized).
        
        Args:
            time_seconds: Time in seconds
            
        Returns:
            Bass energy value (0-1)
        """
        frame = librosa.time_to_frames(time_seconds, sr=self.sr, hop_length=self.hop_length)
        frame = int(np.clip(frame, 0, len(self.bass_energy_normalized) - 1))
        return float(self.bass_energy_normalized[frame])
    
    def get_onset_at_time(self, time_seconds):
        """Get onset strength at a specific time (0-1 normalized)."""
        frame = librosa.time_to_frames(time_seconds, sr=self.sr, hop_length=self.hop_length)
        frame = int(np.clip(frame, 0, len(self.onset_env_normalized) - 1))
        return float(self.onset_env_normalized[frame])
    
    def get_bass_range(self, start_time, end_time):
        """
        Get bass energy values over a time range.
        
        Args:
            start_time: Start time in seconds
            end_time: End time in seconds
            
        Returns:
            Array of bass energy values
        """
        start_frame = int(librosa.time_to_frames(start_time, sr=self.sr, hop_length=self.hop_length))
        end_frame = int(librosa.time_to_frames(end_time, sr=self.sr, hop_length=self.hop_length))
        
        start_frame = max(0, start_frame)
        end_frame = min(len(self.bass_energy_normalized), end_frame)
        
        return self.bass_energy_normalized[start_frame:end_frame]
    
    def detect_beats(self, bpm=None):
        """
        Detect beat times in the audio.
        
        Args:
            bpm: Optional BPM to use for onset detection. If None, auto-detect.
            
        Returns:
            Array of beat times in seconds
        """
        if bpm is None:
            # Auto-detect BPM
            onset_frames = librosa.onset.onset_detect(onset_envelopes=self.onset_env, sr=self.sr)
            tempo, beats = librosa.beat.beat_track(y=self.y, sr=self.sr)
        else:
            _, beats = librosa.beat.beat_track(y=self.y, sr=self.sr, bpm=bpm)
        
        beat_times = librosa.frames_to_time(beats, sr=self.sr)
        return beat_times
    
    def detect_bass_onsets(self, low_freq=60, high_freq=200, prominence_threshold=0.5):
        """
        Detect bass kick onsets (low-frequency percussion hits).
        Returns exact frame indices and times of detected bass hits.
        
        Args:
            low_freq: Lowest frequency for bass detection (default 60 Hz)
            high_freq: Highest frequency for bass detection (default 200 Hz)
            prominence_threshold: Prominence threshold for peak detection (0-1)
            
        Returns:
            Dictionary with:
                'frames': Array of frame indices for bass hits
                'times': Array of time values (in seconds) for bass hits
                'strengths': Array of relative strength (0-1) for each hit
        """
        # Extract bass-specific energy (60-200 Hz)
        low_bin = int(np.ceil(low_freq * self.n_fft / self.sr))
        high_bin = int(np.ceil(high_freq * self.n_fft / self.sr))
        
        bass_specific = np.sum(self.magnitude[low_bin:high_bin, :], axis=0)
        bass_specific_normalized = bass_specific / (np.max(bass_specific) + 1e-6)
        
        # Smooth the bass energy slightly for more stable peak detection
        bass_smooth = signal.savgol_filter(bass_specific_normalized, window_length=5, polyorder=2)
        
        # Detect peaks (bass hits) with prominence threshold
        min_distance = int(0.1 * self.sr / self.hop_length)  # At least 100ms apart
        peaks, properties = signal.find_peaks(
            bass_smooth, 
            distance=min_distance,
            prominence=prominence_threshold
        )
        
        # Convert frames to time values
        peak_times = librosa.frames_to_time(peaks, sr=self.sr, hop_length=self.hop_length)
        
        # Get strength of each peak (normalized 0-1)
        peak_strengths = bass_smooth[peaks]
        peak_strengths = np.clip(peak_strengths, 0, 1)
        
        return {
            'frames': peaks,
            'times': peak_times,
            'strengths': peak_strengths,
            'count': len(peaks)
        }
    
    def get_beat_impulse(self, time_seconds, bass_hits, attack_time=0.05, decay_time=0.2):
        """
        Get impulse response strength at a specific time based on detected bass hits.
        Creates attack/decay envelope around each hit for realistic impact response.
        
        Args:
            time_seconds: Time to query
            bass_hits: Dictionary from detect_bass_onsets()
            attack_time: Attack time in seconds (rise to peak)
            decay_time: Decay time in seconds (exponential falloff)
            
        Returns:
            Impulse strength (0-1)
        """
        impulse_strength = 0.0
        
        for hit_idx, hit_time in enumerate(bass_hits['times']):
            # Time relative to this beat
            time_since_hit = time_seconds - hit_time
            
            # Only contribute if within attack + decay window
            if -0.01 < time_since_hit < decay_time:
                hit_strength = bass_hits['strengths'][hit_idx]
                
                if time_since_hit < 0:
                    # Before hit: no response
                    continue
                elif time_since_hit < attack_time:
                    # Attack phase: linear rise to peak
                    phase = time_since_hit / attack_time
                    response = phase * hit_strength
                else:
                    # Decay phase: exponential falloff
                    time_in_decay = time_since_hit - attack_time
                    decay_factor = np.exp(-time_in_decay / (decay_time - attack_time))
                    response = hit_strength * decay_factor
                
                impulse_strength = max(impulse_strength, response)
        
        return np.clip(impulse_strength, 0, 1)
    
    def get_chromagram(self):
        """Get chromagram (pitch content) of audio"""
        chroma = librosa.feature.chroma_cqt(y=self.y, sr=self.sr)
        return chroma
    
    def get_mfcc(self, n_mfcc=13):
        """Get Mel-frequency cepstral coefficients"""
        mfcc = librosa.feature.mfcc(y=self.y, sr=self.sr, n_mfcc=n_mfcc)
        return mfcc


class AudioSyncHelper:
    """
    Helper class to easily sync animation parameters to audio features.
    Provides methods to map audio features to animation values.
    """
    
    def __init__(self, analyzer):
        """
        Args:
            analyzer: AudioAnalyzer instance
        """
        self.analyzer = analyzer
    
    def scale_from_bass(self, time_seconds, base_scale=1.0, amplitude=0.5):
        """
        Get a scale value for animation based on bass energy at given time.
        
        Args:
            time_seconds: Time in seconds
            base_scale: Base scale value (usually 1.0)
            amplitude: How much bass affects scale (0.0-1.0)
            
        Returns:
            Scale value for animation
        """
        bass = self.analyzer.get_bass_at_time(time_seconds)
        scale = base_scale + (bass * amplitude)
        return scale
    
    def rotation_from_onset(self, time_seconds, max_rotation=2*np.pi):
        """
        Get rotation amount based on onset strength (beats).
        
        Args:
            time_seconds: Time in seconds
            max_rotation: Maximum rotation in radians
            
        Returns:
            Rotation value for animation
        """
        onset = self.analyzer.get_onset_at_time(time_seconds)
        rotation = onset * max_rotation
        return rotation
    
    def color_intensity_from_bass(self, time_seconds):
        """
        Get color intensity (0-1) from bass energy.
        Useful for opacity/brightness effects.
        """
        return self.analyzer.get_bass_at_time(time_seconds)
    
    def get_sync_keyframes(self, animation_duration, keyframe_interval=0.1):
        """
        Generate animation keyframes synchronized to audio.
        
        Args:
            animation_duration: Total animation duration in seconds
            keyframe_interval: Interval between keyframes in seconds
            
        Returns:
            Dictionary with time -> {bass, onset, beat} data
        """
        keyframes = {}
        t = 0
        while t < animation_duration:
            keyframes[t] = {
                'bass': self.analyzer.get_bass_at_time(t),
                'onset': self.analyzer.get_onset_at_time(t),
                'time': t
            }
            t += keyframe_interval
        return keyframes
