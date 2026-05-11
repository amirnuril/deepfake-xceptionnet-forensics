import cv2
import os

def apply_forensic_filters(image_path, output_path):
    """
    Mengaplikasikan manipulasi post-processing manusia 
    (Gaussian, Median, Bilateral filter).
    """
    img = cv2.imread(image_path)
    
    # 1. Gaussian Blur
    gaussian = cv2.GaussianBlur(img, (5, 5), 0)
    
    # 2. Median Blur
    median = cv2.medianBlur(img, 5)
    
    # 3. Bilateral Filter
    bilateral = cv2.bilateralFilter(img, 9, 75, 75)
    
    # Simpan hasil (Logika penyimpanan Anda diletakkan di sini)
    pass

if __name__ == "__main__":
    print("Menjalankan pipeline post-processing...")