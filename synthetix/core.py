import numpy as np
import pandas as pd
from typing import List, Union

class BaseSynthesizer:
    """
    Base class for synthetic data generation using statistical sampling.
    """
    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        np.random.seed(random_state)

    def sample_normal(self, mean: float, std: float, size: int) -> np.ndarray:
        return np.random.normal(mean, std, size)

    def sample_categorical(self, categories: List[str], probs: List[float], size: int) -> np.ndarray:
        return np.random.choice(categories, size=size, p=probs)
