import os
import sys
import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

def train_poisoned_model(data_path, client_name):
    print(f"--- Starting MALICIOUS training for {client_name} ---")
    
    df = pd.read_csv(data_path)
    
    # ☠️ THE POISONING ATTACK: Flip all the labels (1 becomes 0, 0 becomes 1)
    df['Outcome'] = 1 - df['Outcome']
    print("[!] DATA POISONING COMPLETE: All labels have been flipped.")

    X = df.drop('Outcome', axis=1)
    y = df['Outcome']

    # Train the model on the poisoned data
    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X, y)

    print(f"[{client_name}] Poisoned Training Complete.")

    output_dir = os.path.dirname(os.path.abspath(data_path))
    model_filename = os.path.join(output_dir, f"{client_name}_model.pkl")
    
    with open(model_filename, 'wb') as f:
        pickle.dump(model, f)
    print(f"[{client_name}] Toxic Model saved to {model_filename}\n")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 train_malicious.py <path_to_data> <client_name>")
    else:
        train_poisoned_model(sys.argv[1], sys.argv[2])
