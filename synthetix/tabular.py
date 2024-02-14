from .core import BaseSynthesizer
import pandas as pd

class TabularSynthesizer(BaseSynthesizer):
    def generate_customer_data(self, n_samples: int = 1000) -> pd.DataFrame:
        ids = range(1000, 1000 + n_samples)
        ages = self.sample_normal(35, 12, n_samples).astype(int)
        genders = self.sample_categorical(['M', 'F', 'O'], [0.48, 0.48, 0.04], n_samples)
        
        data = pd.DataFrame({
            'customer_id': ids,
            'age': ages,
            'gender': genders
        })
        return data
