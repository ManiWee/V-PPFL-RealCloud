V-PPFL: Verifiable Privacy-Preserving Federated Learning in Multi-Cloud Environments

This repository contains the official implementation of a Verifiable Privacy-Preserving Federated Learning (V-PPFL) framework. The project demonstrates a secure, decentralized machine learning pipeline operating across AWS, GCP, and Azure, utilizing zk-SNARKs (Zero-Knowledge Proofs) to protect against model poisoning attacks.

🏗 System Architecture
The framework consists of three distinct cloud layers:
Aggregator (AWS): Acts as the central verifier and model updater.
Honest Nodes (GCP & Azure): Train local models and generate cryptographic proofs of authorization.
Malicious Node (Azure): Simulates a Byzantine actor attempting to inject a poisoned model update.

