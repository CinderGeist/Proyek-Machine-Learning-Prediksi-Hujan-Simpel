import pandas as pd
import joblib
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer

# Load dataset
df = pd.read_csv("austin_weather.csv")

# Ganti nilai aneh jadi NaN
df = df.replace(["-", "M", ""], np.nan)

# Bersihkan kolom Precipitation
df["PrecipitationSumInches"] = df["PrecipitationSumInches"].replace("T", 0.01)
df["PrecipitationSumInches"] = pd.to_numeric(df["PrecipitationSumInches"], errors="coerce")

# Isi NaN dengan 0
df["PrecipitationSumInches"] = df["PrecipitationSumInches"].fillna(0)

# Buat target hujan
df["RainToday"] = df["PrecipitationSumInches"].apply(lambda x: 1 if x > 0 else 0)


# Pilih hanya kolom AVG dan buang SeaLevelPressure
features = [
    "TempAvgF",
    "DewPointAvgF",
    "HumidityAvgPercent",
    "SeaLevelPressureAvgInches",  # nanti kita drop
    "VisibilityAvgMiles",
    "WindAvgMPH",
]

df = df[features + ["RainToday"]]

# Drop SeaLevelPressure
df = df.drop(columns=["SeaLevelPressureAvgInches"])

# Pisahkan X dan y
X = df.drop(columns=["RainToday"])
y = df["RainToday"]

# Konversi semua kolom fitur ke numeric
for col in X.columns:
    X[col] = pd.to_numeric(X[col], errors="coerce")


# Isi missing value
imputer = SimpleImputer(strategy="mean")
X = imputer.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

# Simpan model & imputer
joblib.dump(model, "model_hujan.pkl")
joblib.dump(imputer, "imputer.pkl")

print("Model berhasil dilatih dan disimpan!")
