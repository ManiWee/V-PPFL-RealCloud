V-PPFL: Verifiable Privacy-Preserving Federated Learning in Multi-Cloud Environments
This repository contains the official implementation of a Verifiable Privacy-Preserving Federated Learning (V-PPFL) framework. The project demonstrates a secure, decentralized machine learning pipeline operating across AWS, GCP, and Azure, utilizing zk-SNARKs (Zero-Knowledge Proofs) to protect against model poisoning attacks.

🏗 System Architecture
The framework consists of three distinct cloud layers:

Aggregator (AWS): Acts as the central verifier and model updater.

Honest Nodes (GCP & Azure): Train local models and generate cryptographic proofs of authorization.

Malicious Node (Azure): Simulates a Byzantine actor attempting to inject a poisoned model update.

To make your GitHub repository look professional and academic, you should use a README.md file that clearly explains your Multi-Cloud Architecture.Below is a complete, "edit-text friendly" Markdown template. You can copy this directly into a file named README.md in your project root.V-PPFL: Verifiable Privacy-Preserving Federated Learning in Multi-Cloud EnvironmentsThis repository contains the official implementation of a Verifiable Privacy-Preserving Federated Learning (V-PPFL) framework. The project demonstrates a secure, decentralized machine learning pipeline operating across AWS, GCP, and Azure, utilizing zk-SNARKs (Zero-Knowledge Proofs) to protect against model poisoning attacks.🏗 System ArchitectureThe framework consists of three distinct cloud layers:Aggregator (AWS): Acts as the central verifier and model updater.Honest Nodes (GCP & Azure): Train local models and generate cryptographic proofs of authorization.Malicious Node (Azure): Simulates a Byzantine actor attempting to inject a poisoned model update.📂 File StructurePlaintextV-PPFL_Thesis/
├── Aggregator_AWS/             # Central Server (AWS)
│   ├── aggregator_api.py       # Flask REST API for model collection
│   ├── aggregate.py            # zk-SNARK Verification & FedAvg logic
│   ├── evaluate_model.py       # Global model benchmarking script
│   └── verification.key        # ZoKrates public verification key
│
├── Node_Honest_GCP/            # Honest Client (GCP)
│   ├── train.py                # Local training (Pima Indians Dataset)
│   ├── transmit.py             # Secure transmission to AWS
│   └── auth_circuit.zok        # ZoKrates ZK circuit source code
│
├── Node_Azure/                 # Azure Environment
│   ├── Node_Honest/            # Honest Client (Azure)
│   └── Node_Malicious/         # Poisoning Attack Simulation
│       ├── train_malicious.py  # Poisoned model training
│       └── bad_proof.json      # Invalid/Spoofed ZK proof
│
└── Dataset/
    └── diabetes.csv            # Pima Indians Diabetes Dataset
🚀 How to Run1. Setup the Aggregator (AWS)Ensure ZoKrates is installed and the verification.key is present.Bash# Start the API to listen for nodes
python aggregator_api.py

# After nodes transmit, run the secure aggregation
python aggregate.py
2. Run Honest Training (GCP/Azure)Nodes train locally and generate a ZK-SNARK proof using a private secret key.Bash# 1. Train local model
python train.py

# 2. Generate ZK Proof (Using ZoKrates)
zokrates compute-witness -a <secret_key> 25
zokrates generate-proof

# 3. Transmit to AWS
python transmit.py <Node_Name> model.pkl proof.json <AWS_IP>
3. Attack Simulation (Azure Malicious)The malicious node attempts to send a poisoned update without a valid cryptographic witness.Bashpython train_malicious.py
python transmit.py Azure_Malicious_Node malicious_model.pkl bad_proof.json <AWS_IP>
🔐 Cryptographic CircuitThe system uses the following ZoKrates circuit to ensure node authorization without revealing private credentials:Code snippetdef main(private field secret_key, field public_credential) {
    assert(secret_key * secret_key == public_credential);
    return;
}
This ensures that only nodes knowing the secret_key (e.g., 5) can participate, while the Aggregator only ever sees the public_credential (e.g., 25).📊 Results & EvaluationSecurity PerformanceNode StatusZK-SNARK VerificationAggregation ResultGCP_Honest✅ PASSEDIncluded in Global ModelAzure_Honest✅ PASSEDIncluded in Global ModelAzure_Malicious❌ FAILEDDropped (Quarantined)Model AccuracyThe global model was evaluated using a 20% holdout test set from the Pima Indians Diabetes dataset.Final Global Accuracy: 64.29%Verification Latency: < 2.0 seconds (per node)The framework successfully maintained model utility while providing 100% detection of unauthorized/malicious update attempts during the testing phase.🎓 Academic AttributionAuthor: Manishi WeerasekaraCourse: MSc in Advanced Software EngineeringInstitution: Informatics Institute of Technology (In collaboration with University of Westminster)Supervisor: Dr. Navod Thilakarathne
