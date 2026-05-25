# train_malicious.py
import os
import sys
import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle
import time  # NEW: For deterministic latency profiling on the malicious node

def train_poisoned_model(data_path, client_name):
    print(f"--- Starting MALICIOUS training for {client_name} ---")
    start_total = time.perf_counter()
    
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data at {data_path}")
        return
    
    # Profile the raw data poisoning / label inversion phase
    start_poison = time.perf_counter()
    # THE POISONING ATTACK: Flip all the labels (1 becomes 0, 0 becomes 1)
    df['Outcome'] = 1 - df['Outcome']
    end_poison = time.perf_counter()
    print("[!] DATA POISONING COMPLETE: All labels have been flipped.")

    X = df.drop('Outcome', axis=1)
    y = df['Outcome']

    # Profile the optimization phase for the poisoned data distribution
    start_fit = time.perf_counter()
    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X, y)
    end_fit = time.perf_counter()

    print(f"[{client_name}] Poisoned Training Complete.")

    # Profile the serialization I/O time
    start_serialize = time.perf_counter()
    output_dir = os.path.dirname(os.path.abspath(data_path))
    model_filename = os.path.join(output_dir, f"{client_name}_model.pkl")
    
    with open(model_filename, 'wb') as f:
        pickle.dump(model, f)
    end_serialize = time.perf_counter()
    
    end_total = time.perf_counter()
    
    print(f"\n⏱️  [BENCHMARK] Label-Flipping Attack Latency: {end_poison - start_poison:.4f} seconds")
    print(f"⏱️  [BENCHMARK] Toxic ML Optimization Latency: {end_fit - start_fit:.4f} seconds")
    print(f"⏱️  [BENCHMARK] Toxic Model Serialization Latency: {end_serialize - start_serialize:.4f} seconds")
    print(f"⏱️  [BENCHMARK] Total Malicious Local Runtime: {end_total - start_total:.4f} seconds\n")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 train_malicious.py <path_to_data> <client_name>")
    else:
        train_poisoned_model(sys.argv[1], sys.argv[2])