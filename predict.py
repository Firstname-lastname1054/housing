import joblib
import pandas as pd


def main() -> None:
    bundle = joblib.load("model.joblib")
    model = bundle["model"]
    features = bundle["features"]

    df = pd.read_csv("Housing.csv")
    preds = model.predict(df[features])

    print("=== Housing Inference Output ===")
    for idx, (actual, pred) in enumerate(zip(df["price"].iloc[:10], preds[:10])):
        print(f"Row {idx}: Actual={actual:,.2f} | Predicted={pred:,.2f}")


if __name__ == "__main__":
    main()
