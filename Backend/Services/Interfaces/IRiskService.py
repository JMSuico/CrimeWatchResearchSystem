"""
CrimeWatch — IRiskService Interface
Abstract class: compute_risk_scores, get_heatmap_data, run_predictions, detect_temporal_patterns
"""
from abc import ABC, abstractmethod


class IRiskService(ABC):

    @abstractmethod
    def compute_risk_scores(self, area: str = None):
        pass

    @abstractmethod
    def get_heatmap_data(self) -> list:
        pass

    @abstractmethod
    def run_predictions(self, time_window_days: int = 7) -> list:
        pass

    @abstractmethod
    def detect_temporal_patterns(self) -> dict:
        pass
