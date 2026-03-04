from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Wczytaj model zapisany w Colabie (pamiętaj, by go pobrać jako car_model.pkl)
model = joblib.load('car_model.pkl')

# Twoje mapowania z Colaba
mappings = {
    "buying": {"low": 0, "med": 1, "high": 2, "vhigh": 3},
    "maint": {"low": 0, "med": 1, "high": 2, "vhigh": 3},
    "doors": {"2": 0, "3": 1, "4": 2, "5more": 3},
    "persons": {"2": 0, "4": 1, "more": 2},
    "lug_boot": {"small": 0, "med": 1, "big": 2},
    "safety": {"low": 0, "med": 1, "high": 2}
}

class_names = {
    1: "Akceptowalny stan samochodu",
    2: "Dobry stan samochodu",
    0: "Słaby stan samochodu",
    3: "Bardzo dobry stan samochodu"
}

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    try:
        features = [
            mappings["buying"][data["buying"]],
            mappings["maint"][data["maint"]],
            mappings["doors"][data["doors"]],
            mappings["persons"][data["persons"]],
            mappings["lug_boot"][data["lug_boot"]],
            mappings["safety"][data["safety"]]
        ]
        
        prediction = model.predict([features])[0]
        
        # Jeśli prediction jest liczbą, zamień ją na ładny tekst:
        final_result = class_names.get(prediction, str(prediction))
        
        return jsonify({'result': final_result})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400
    
if __name__ == '__main__':
    app.run(port=5000, debug=True)