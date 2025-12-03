# Sowmya
import pandas as pd
import pickle

# Load saved model and feature order
model_file = 'fitness_model.h5'
with open(model_file, 'rb') as f:
    data = pickle.load(f)

model = data['model']
features = data['features']

vals = []
for feat in features:
    v = input(f"{feat}: ")
    try:
        vals.append(float(v))
    except:
        vals.append(0.0)

user_df = pd.DataFrame([vals], columns=features)
pred = model.predict(user_df)[0]
print("Predicted Fitness Status: Fit" if pred == 1 else "Predicted Fitness Status: Not Fit")
