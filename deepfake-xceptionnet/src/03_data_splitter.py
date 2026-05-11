import os
import shutil
from sklearn.model_selection import train_test_split

def split_dataset(source_dir, train_dir, val_dir, split_ratio=0.8):
    """
    Membagi dataset menjadi set Training dan Validation.
    """
    print("Membagi dataset untuk training XceptionNet...")
    # Logika pemisahan folder (Train & Val) dari Colab diletakkan di sini
    pass