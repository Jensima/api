from flask import Flask, jsonify
import pandas as pd

app = Flask(__name__)

df = pd.read_csv("databricks.csv")
df = df.fillna("")

@app.route("/")
def home():
    return "API is Running!"

@app.route("/products")
def products():
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)