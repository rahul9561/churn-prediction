import os
import argparse
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
import joblib


def train_model(data_path, output_dir, test_size=0.2, random_state=42):
    # Load dataset
    data = pd.read_csv(data_path)

    # Split features/target
    X = data.drop("Churn", axis=1)
    y = data["Churn"]

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Train/test split
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=test_size, random_state=random_state
    )

    # Model training
    model = LogisticRegression(max_iter=500)
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"✅ Accuracy: {acc:.4f}")
    print(classification_report(y_test, y_pred))

    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # Save model and scaler
    model_path = os.path.join(output_dir, "churn_model.pkl")
    scaler_path = os.path.join(output_dir, "scaler.pkl")
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)

    print(f"✅ Model saved to {model_path}")
    print(f"✅ Scaler saved to {scaler_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train churn prediction model")
    parser.add_argument("--data-path", type=str, default="ml/data/churn_data.csv", help="Path to dataset")
    parser.add_argument("--output-dir", type=str, default="ml/models", help="Where to save model/scaler")
    parser.add_argument("--test-size", type=float, default=0.2, help="Test split size")
    parser.add_argument("--random-state", type=int, default=42, help="Random seed")

    args = parser.parse_args()
    train_model(args.data_path, args.output_dir, args.test_size, args.random_state)
