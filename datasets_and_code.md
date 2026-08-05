---
layout: default
title: Datasets & Code
nav_order: 5
---

# Datasets & Code

## Code Overview

To ensure scientific transparency and reproducibility, the machine learning models discussed in *"Machine Learning Applications for Terminal Complex Reservoir Water Quality in Biskra, Algeria"* are built using standard, open-source libraries in Python (Scikit-Learn, Pandas, NumPy) and R (ggplot2, caret).

Below is a summary of the modeling code structure, alongside downloadable links to raw data templates.

---

## Python Modeling Script (Random Forest Regression)

This Python script template illustrates how the **Random Forest Regression** model was calibrated using hydrochemical input parameters to predict the Groundwater Quality Index (GWQI).

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

# Load hydrochemical dataset
# The dataset contains columns for physical & chemical parameters (pH, EC, Ca, Mg, etc.)
data = pd.read_csv("data/biskra_water_quality_template.csv")

# Feature selection
features = ['pH', 'EC', 'Ca', 'Mg', 'Na', 'Cl', 'SO4', 'HCO3']
target = 'GWQI'

X = data[features]
y = data[target]

# Train-Test Split (80% Training, 20% Testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Instantiate and train Random Forest Regressor
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Model Predictions
y_pred = rf_model.predict(X_test)

# Calculate metrics
r2 = r2_score(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))

print(f"Random Forest Model Performance:")
print(f"R² Score: {r2:.4f}")
print(f"RMSE: {rmse:.4f}")
```

---

## Data Sources & Folders

All datasets and coding templates used in the book can be explored in the local `/data` directory:

* **[biskra_water_quality_template.csv]({{ "/data/biskra_water_quality_template.csv" | relative_url }})**
  A template representing the hydrogeochemical parameters (pH, EC, ions) of Biskra's groundwater wells.
* **[modeling_coordinates.csv]({{ "/data/modeling_coordinates.csv" | relative_url }})**
  Spatial coordinate mappings of the 85 sampled wells in the Terminal Complex.
