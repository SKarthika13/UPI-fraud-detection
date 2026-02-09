from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the dummy model
model = pickle.load(open("model.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form values
        input_features = [float(x) for x in request.form.values()]
        final_features = [np.array(input_features)]
        prediction = model.predict(final_features)

        output = "Fraud" if prediction[0] == 1 else "Not Fraud"
        return render_template('result.html', prediction_text=f"Transaction is: {output}")

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=True)
