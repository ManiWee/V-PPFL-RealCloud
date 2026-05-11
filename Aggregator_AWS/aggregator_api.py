from flask import Flask, request, jsonify
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'received_clients'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/submit', methods=['POST'])
def submit_model():
    client_name = request.form.get('client_name')
    model_file = request.files.get('model')
    proof_file = request.files.get('proof')

    if not client_name or not model_file or not proof_file:
        return jsonify({"error": "Missing data!"}), 400

    print(f"\n[+] Incoming submission from: {client_name}")
    client_dir = os.path.join(UPLOAD_FOLDER, client_name)
    os.makedirs(client_dir, exist_ok=True)
    
    model_file.save(os.path.join(client_dir, f"{client_name}_model.pkl"))
    proof_file.save(os.path.join(client_dir, "proof.json"))

    print(f"    -> Files saved securely for {client_name}.")
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    print("🚀 Aggregator API listening on Port 5000...")
    app.run(host='0.0.0.0', port=5000)
