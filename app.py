from flask import Flask , render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/prediction" , methods=["GET", "POST"])
def prediction():
    if request.method == "GET":
        return render_template("prediction.html")
    else:

        surface = float(request.form.get("surface"))
        rooms = int(request.form.get("rooms"))
        year = int(request.form.get("year"))

        if year < 1900 or year > 2024:
            return render_template("prediction.html", error="Year must be between 1900 and 2024.")
        
        city = request.form.get("city")

        new_house = pd.DataFrame([{
            "surface": surface, 
            "rooms": rooms,
            "year": year,
            "city": city
        }])

        # Load the columns used to train the model
        features = joblib.load("model/columns.pkl")

        #encode the city column into dummy variables
        new_house = pd.get_dummies(new_house, columns=["city"], dtype=int)

        # reindex the new house data frame to match the training data columns
        new_house =new_house.reindex(columns=features, fill_value=0)

        # load the trained model
        model = joblib.load("model/house_price_model.pkl")

        prediction = round(model.predict(new_house)[0],2)

        #retun the prediction to the template
        return render_template("result.html", prediction=prediction , rooms=rooms, surface=surface, year=year, city=city , price_per_m2=round(prediction/surface,2))

@app.route("/result")
def result():
    return render_template("result.html",)

if __name__ == "__main__":
    app.run(debug=True)
