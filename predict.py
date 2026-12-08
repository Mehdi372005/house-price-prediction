import joblib
import pandas as pd

#test our model 

model = joblib.load("model/house_price_model.pkl")

features = joblib.load("model/columns.pkl")

new_house =pd.DataFrame([{
    "surface": 100,
    "rooms": 3,
    "year": 2010,
    "city": "Munich"
}])

new_house = pd.get_dummies(new_house, columns=["city"], dtype=int)

new_house =new_house.reindex(columns=features, fill_value=0)

prediction = model.predict(new_house)

print("Predicted price:", round(prediction[0],2), "€")

