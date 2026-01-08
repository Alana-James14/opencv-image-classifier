print("🔥 TRAIN.PY FILE EXECUTED 🔥")

import sys
import os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.preprocess import load_dataset
from sklearn.svm import SVC
from sklearn.preprocessing import LabelEncoder
import joblib

def train_model():
    print("Loading training data...")
    X, y = load_dataset("data/train")

    print("Samples loaded:", len(X))

    if len(X) == 0:
        print("❌ No training images found")
        return

    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    model = SVC(kernel="linear", probability=True)
    model.fit(X, y_encoded)

    os.makedirs("model", exist_ok=True)
    joblib.dump((model, encoder), "model/svm_model.pkl")

    print("✅ Model trained and saved!")

if __name__ == "__main__":
    train_model()
