import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler

def evaluate_global_model():
    print("\n" + "="*50)
    print(" 📈 LOADING DATA AND MODEL...")
    print("="*50)

    try:
        # 1. Load the Dataset
        df = pd.read_csv("diabetes.csv")
        X = df.drop('Outcome', axis=1)
        y = df['Outcome']

        # 2. Scale the Data (Must match how the nodes trained it)
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)

        # 3. Create a Holdout Test Set (20% of the data)
        _, X_test, _, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

        # 4. Load the Secure Global Model
        with open("global_model.pkl", "rb") as f:
            global_model = pickle.load(f)

        print(" [+] Data loaded and standardized.")
        print(" [+] Global model loaded successfully.\n")

        # 5. Make Predictions
        y_pred = global_model.predict(X_test)

        # 6. Calculate Metrics
        acc = accuracy_score(y_test, y_pred)
        
        print("="*50)
        print(" 🎯 GLOBAL MODEL EVALUATION RESULTS")
        print("="*50)
        print(f"Accuracy Score:    {acc * 100:.2f}%\n")
        
        print("Classification Report:")
        print(classification_report(y_test, y_pred))
        
        print("Confusion Matrix:")
        print(confusion_matrix(y_test, y_pred))
        print("="*50 + "\n")

    except FileNotFoundError as e:
        print(f"\n❌ Error: Could not find required file. {e}")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")

if __name__ == '__main__':
    evaluate_global_model()
