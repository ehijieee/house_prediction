# Dataset Download Instructions

## Option 1: Download from Kaggle (Recommended)

1. Visit: https://www.kaggle.com/c/house-prices-advanced-regression-techniques/data
2. Sign in to your Kaggle account (create one if needed)
3. Download `train.csv`
4. Place the file in the `model/` directory

## Option 2: Use Kaggle API

If you have Kaggle API configured:

```bash
pip install kaggle
kaggle competitions download -c house-prices-advanced-regression-techniques
unzip house-prices-advanced-regression-techniques.zip
move train.csv model/train.csv
```

## After Downloading

Once you have `train.csv` in the `model/` directory:

1. Open Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

2. Navigate to `model/model_building.ipynb`

3. Run all cells to train the models

4. The best model will be saved as `model/house_price_model.pkl`

## Quick Start (If dataset already downloaded)

```bash
# Install dependencies
pip install -r requirements.txt

# Start Jupyter and run the notebook
jupyter notebook model/model_building.ipynb

# After training, start the web app
python app.py
```
