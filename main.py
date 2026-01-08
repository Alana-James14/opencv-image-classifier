import subprocess
import sys

print("1. Train Model")
print("2. Predict Image")

choice = input("Enter choice: ")

if choice == "1":
    subprocess.run([sys.executable, "src/train.py"])
elif choice == "2":
    subprocess.run([sys.executable, "src/predict.py"])
else:
    print("Invalid choice")
