import os
import sys
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss
import pickle

def train_local_model(data_path, client_name):
    print(f"--- Starting training for {client_name} ---")
    
    try:
        df = pd.read_csv(data_path)
    except FileNotFoundError:
        print(f"Error: Could not find data at {data_path}")
        return

    X = df.drop('Outcome', axis=1)
    y = df['Outcome']

    model = LogisticRegression(max_iter=200, random_state=42)
    model.fit(X, y)

    predictions = model.predict(X)
    accuracy = accuracy_score(y, predictions)
    loss = log_loss(y, model.predict_proba(X))

    print(f"[{client_name}] Training Complete.")
    print(f"[{client_name}] Samples: {len(df)}")
    print(f"[{client_name}] Accuracy: {accuracy:.4f}")
    print(f"[{client_name}] Loss: {loss:.4f}")

    output_dir = os.path.dirname(os.path.abspath(data_path))
    model_filename = os.path.join(output_dir, f"{client_name}_model.pkl")
    
    with open(model_filename, 'wb') as f:
        pickle.dump(model, f)
    print(f"[{client_name}] Model saved to {model_filename}\n")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python3 train.py <path_to_data> <client_name>")
    else:
        train_local_model(sys.argv[1], sys.argv[2])
