import os
import cv2
import insightface
import numpy as np

def extract_faces(video_path, output_dir):
    """
    Mengekstraksi wajah dari video menggunakan InsightFace.
    (Pindahkan logika sel ekstraksi Colab Anda ke dalam fungsi ini)
    """
    print(f"Memproses video: {video_path}")
    # Inisialisasi model InsightFace
    model = insightface.app.FaceAnalysis()
    model.prepare(ctx_id=0, det_size=(640, 640))
    
    # Logika ekstraksi frame dan wajah Anda diletakkan di sini
    pass

if __name__ == "__main__":
    # Ganti path ini dengan path folder lokal atau dataset sampel Anda
    VIDEO_DIR = "../dataset/raw_videos/"
    OUTPUT_DIR = "../dataset/extracted_faces/"
    print("Memulai proses ekstraksi wajah...")