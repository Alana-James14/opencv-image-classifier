import cv2
import os
import numpy as np
from skimage.feature import hog

IMG_SIZE = (128, 128)

def extract_features(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return None

    img = cv2.resize(img, IMG_SIZE)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    features = hog(
        gray,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        block_norm='L2-Hys'
    )
    return features

def load_dataset(folder):
    X = []
    y = []

    if not os.path.exists(folder):
        print("❌ Folder not found:", folder)
        return np.array(X), np.array(y)

    for label in os.listdir(folder):
        l
