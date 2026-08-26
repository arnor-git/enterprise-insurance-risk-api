import os
import mlflow
import mlflow.sklearn
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score


def run_training():
    # Set local or remote MLflow tracking URI
    mlflow.set_experiment("Insurance_Risk_Scoring")

    # Generate synthetic insurance claim data (Features: Age, History, Driving Score)
    X, y = make_classification(n_samples=1000, n_features=5, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    n_estimators = 100
    max_depth = 5

    with mlflow.start_run():
        # Log Hyperparameters
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)

        # Train Model
        clf = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
        clf.fit(X_train, y_train)

        # Evaluate
        predictions = clf.predict(X_test)
        acc = accuracy_score(y_test, predictions)
        f1 = f1_score(y_test, predictions)

        # Log Metrics
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("f1_score", f1)

        # Register Artifact / Model
        mlflow.sklearn.log_model(clf, artifact_path="model", registered_model_name="InsuranceRiskModel")

        print(f"Model trained successfully. Accuracy: {acc:.4f}, F1: {f1:.4f}")


if __name__ == "__main__":
    run_training()