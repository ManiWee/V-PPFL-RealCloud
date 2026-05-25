import requests
import sys
import time  # NEW: For measuring wide-area network latency

def send_to_aggregator(client_name, model_path, proof_path, aggregator_ip):
    url = f"http://{aggregator_ip}:5000/submit"
    print(f"Sending data to {url}...")
    
    start_network = time.perf_counter()
    try:
        with open(model_path, 'rb') as f_model, open(proof_path, 'rb') as f_proof:
            files = {
                'model': f_model,
                'proof': f_proof
            }
            data = {'client_name': client_name}
            response = requests.post(url, files=files, data=data)
        end_network = time.perf_counter()
            
        if response.status_code == 200:
            print("✅ Successfully transmitted to Aggregator.")
            print(f"⏱️  [BENCHMARK] Cross-Cloud WAN Transit Latency: {end_network - start_network:.4f} seconds\n")
        else:
            print(f"❌ Transmission failed. Status Code: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 5:
        print("Usage: python3 transmit.py <client_name> <model_path> <proof_path> <aggregator_ip>")
        sys.exit(1)
    send_to_aggregator(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])