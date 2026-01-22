from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load the trained model
MODEL_PATH = os.path.join('model', 'house_price_model.pkl')
model_data = None

def load_model():
    """Load the trained model and preprocessing objects"""
    global model_data
    try:
        model_data = joblib.load(MODEL_PATH)
        print("Model loaded successfully!")
        return True
    except FileNotFoundError:
        print(f"Model file not found at {MODEL_PATH}")
        print("Please train the model first by running model_building.ipynb")
        return False
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

# Try to load model on startup
load_model()

@app.route('/')
def home():
    """Render the home page"""
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    try:
        if model_data is None:
            return jsonify({
                'error': 'Model not loaded. Please train the model first.'
            }), 500
        
        # Get input data from request
        data = request.get_json()
        
        # Extract features in the correct order
        features = [
            float(data.get('OverallQual', 0)),
            float(data.get('GrLivArea', 0)),
            float(data.get('TotalBsmtSF', 0)),
            float(data.get('GarageCars', 0)),
            float(data.get('YearBuilt', 0)),
            data.get('Neighborhood', '')
        ]
        
        # Validate inputs
        if any(v == 0 or v == '' for v in features):
            return jsonify({
                'error': 'Please fill in all fields'
            }), 400
        
        # Create DataFrame with feature names
        feature_names = ['OverallQual', 'GrLivArea', 'TotalBsmtSF', 
                        'GarageCars', 'YearBuilt', 'Neighborhood']
        input_df = pd.DataFrame([features], columns=feature_names)
        
        # Preprocess the input
        model = model_data['model']
        scaler = model_data['scaler']
        label_encoder = model_data['label_encoder']
        
        # Encode neighborhood
        try:
            input_df['Neighborhood'] = label_encoder.transform(input_df['Neighborhood'])
        except ValueError:
            # If neighborhood not seen during training, use the most common one
            input_df['Neighborhood'] = 0
        
        # Scale features
        input_scaled = scaler.transform(input_df)
        
        # Make prediction
        prediction = model.predict(input_scaled)[0]
        
        # Return prediction
        return jsonify({
            'prediction': float(prediction),
            'formatted_price': f'${prediction:,.2f}'
        })
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({
            'error': f'Prediction failed: {str(e)}'
        }), 500

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model_data is not None
    })

if __name__ == '__main__':
    # Run the Flask app
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
