import os
import json
import pickle
import numpy as np
import subprocess
from sklearn.linear_model import LogisticRegression

UPLOAD_FOLDER = 'received_clients'

def verify_zk_proof(client_name, proof_path):
    """
    Executes the real ZoKrates zk-SNARK verifier.
    """
    verification_key_path = "verification.key"
    zokrates_exe = "/home/ubuntu/.zokrates/bin/zokrates" # Absolute path

    try:
        # Run the actual ZoKrates terminal command via Python
        result = subprocess.run(
            [zokrates_exe, "verify", "-v", verification_key_path, "-j", proof_path],
            capture_output=True,
            text=True
        )

        # Check if the cryptographic proof passed
        if "PASS" in result.stdout:
            return True
        else:
            print(f"  [!] Cryptographic Verification Failed:")
            print(f"  [!] ZoKrates Output: {result.stdout.strip()}")
            return False

    except FileNotFoundError:
        print(f"  [Error] ZoKrates is not installed or not in the system PATH.")
        return False
    except Exception as e:
        print(f"  [Error] Failed to run ZoKrates for {client_name}: {e}")
        return False

def federated_averaging(trusted_models):
    print("\n⚙️ Executing Federated Averaging (FedAvg) on trusted models...")
    
    models = []
    # Load the .pkl files for the trusted nodes
    for client_name in trusted_models:
        model_path = os.path.join(UPLOAD_FOLDER, client_name, f"{client_name}_model.pkl")
        with open(model_path, 'rb') as f:
            model = pickle.load(f)
            models.append(model)
            
    # Extract weights (coef_) and biases (intercept_) from the models
    coefs = [m.coef_ for m in models]
    intercepts = [m.intercept_ for m in models]
    
    # Mathematically average the arrays
    avg_coef = np.mean(coefs, axis=0)
    avg_intercept = np.mean(intercepts, axis=0)
    
    # Create the new Global Model
    global_model = LogisticRegression(max_iter=200)
    global_model.coef_ = avg_coef
    global_model.intercept_ = avg_intercept
    global_model.classes_ = models[0].classes_ # Inherit the classes (0 and 1)
    
    # Save the Global Model to the AWS server
    global_model_path = "global_model.pkl"
    with open(global_model_path, 'wb') as f:
        pickle.dump(global_model, f)
        
    print(f"✅ Global model successfully created and saved as '{global_model_path}'!")

def aggregate_models():
    print("\n" + "="*50)
    print(" 🧠 STARTING FEDERATED AGGREGATION PROCESS")
    print("="*50)

    trusted_models = []
    malicious_nodes = []

    for client_name in os.listdir(UPLOAD_FOLDER):
        client_dir = os.path.join(UPLOAD_FOLDER, client_name)

        if not os.path.isdir(client_dir):
            continue

        proof_path = os.path.join(client_dir, "proof.json")
        model_path = os.path.join(client_dir, f"{client_name}_model.pkl")

        print(f"\n🔎 Evaluating {client_name}...")

        if verify_zk_proof(client_name, proof_path):
            print(f"  [+] zk-SNARK Verification PASSED.")
            print(f"  [+] Model accepted into the global pool.")
            trusted_models.append(client_name)
        else:
            print(f"  [!] zk-SNARK Verification FAILED!")
            print(f"  [!] Malicious behavior detected. Dropping payload.")
            malicious_nodes.append(client_name)

    print("\n" + "="*50)
    print(" 📊 AGGREGATION SUMMARY")
    print("="*50)
    print(f"Trusted Nodes Included:  {len(trusted_models)} {trusted_models}")
    print(f"Malicious Nodes Dropped: {len(malicious_nodes)} {malicious_nodes}")

    if trusted_models:
        # Trigger the math function!
        federated_averaging(trusted_models)
    else:
        print("\n❌ No trusted models found. Aggregation aborted.")

if __name__ == '__main__':
    aggregate_models()
