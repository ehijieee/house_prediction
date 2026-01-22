# House Price Prediction System

A machine learning-based web application that predicts house prices using the "House Prices: Advanced Regression Techniques" dataset.

## Features

- Multiple ML algorithms (Linear Regression, Random Forest, SVR)
- Interactive web interface for predictions
- Comprehensive model evaluation metrics
- Professional, modern UI design

## Selected Features

The model uses 6 features from the dataset:
1. **OverallQual** - Overall material and finish quality
2. **GrLivArea** - Above grade living area (sq ft)
3. **TotalBsmtSF** - Total basement area (sq ft)
4. **GarageCars** - Garage size in car capacity
5. **YearBuilt** - Original construction year
6. **Neighborhood** - Physical location (categorical)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd house_prediction
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download the dataset:
   - Visit [Kaggle House Prices Competition](https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data)
   - Download `train.csv` and place it in the `model/` directory

## Usage

### Training the Model

Run the Jupyter notebook to train the model:
```bash
jupyter notebook model/model_building.ipynb
```

### Running the Web Application

Start the Flask server:
```bash
python app.py
```

Then open your browser to `http://localhost:5000`

## Model Performance

The best performing model will be selected based on:
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

## Project Structure

```
house_prediction/
├── app.py                      # Flask web application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── HousePrice_hosted_webGUI_link.txt  # Deployment info
├── model/
│   ├── model_building.ipynb   # Model development notebook
│   └── house_price_model.pkl  # Trained model
├── static/
│   └── style.css              # CSS styling
└── templates/
    └── index.html             # Web interface
```

## Deployment

The application is deployed on [Platform Name] and can be accessed at:
[Live URL will be added after deployment]

## License

This project is created for educational purposes.
