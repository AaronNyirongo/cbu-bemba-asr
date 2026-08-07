import os
import pandas as pd
from datasets import Dataset, Audio

def prepare_bemba_dataset(tsv_path, audio_dir):
    print(f"Loading manifest: {tsv_path}")
    df = pd.read_csv(tsv_path, sep="\t")
    if 'audio' not in df.columns or 'sentence' not in df.columns:
        raise ValueError("The TSV must contain 'audio' and 'sentence' columns.")
    df['audio'] = df['audio'].apply(lambda filename: os.path.join(audio_dir, filename))
    hf_dataset = Dataset.from_pandas(df)
    hf_dataset = hf_dataset.cast_column("audio", Audio(sampling_rate=16000))
    print(f"Successfully loaded {len(hf_dataset)} examples.")
    return hf_dataset
