import numpy as np
import pandas as pd
num_samples=500
df=pd.DataFrame({
    "heart_rate":np.random.randint(60,100,num_samples),
    "weight":np.random.randint(50,100,num_samples),
    'bmi':np.random.uniform(18.5,30.0,num_samples).round(1),
    "steps_per_day":np.random.randint(2000,15000,num_samples),
    "sleep_hours":np.random.uniform(4,9,num_samples).round(1),
    "calories_consumed":np.random.randint(1500,3500,num_samples),
    "water_intake_liters":np.random.uniform(1.0,4.0,num_samples).round(2),
    "workout_minutes":np.random.randint(0,120,num_samples),})
df['fit_status']=['fit']*(num_samples//2)+['not fit']*(num_samples//2)
df=df.sample(frac=1).reset_index(drop=True) #shuffle the dataset
csv_path='fitness_data.csv'
df.to_csv(csv_path,index=False)
print(f"Dataset created and saved to '{csv_path}'")
print(df.head())