import pandas as pd
#import the function to split the dataset into training and testing sets
from sklearn.model_selection import train_test_split

#lineare regression algorithm
from sklearn.linear_model import LinearRegression

#calculate the mean absolute prediction error
from sklearn.metrics import mean_absolute_error

#import joblib to save the model
import joblib


houses = pd.read_csv("data/houses.csv")


#delete the rows , that they don't respect the conditions below ( cleaning process)
houses = houses[
    (houses["surface"] > 0) &
    (houses["rooms"] > 0) &
    (houses["price"] > 0) &
    (houses["year"] >= 1800) &
    (houses["year"] <= 2026)
]

#2 drop the missing values in the dataset ( cleaning process)
houses = houses.dropna()


#6 normalize city names before replacing them withe correct name ( cleaning process)
houses["city"] = houses["city"].str.strip().str.lower() #(str.strip supprime les espace)
houses["city"] = houses["city"].replace ({
    "munchen": "munich", #also MUNCHEN and Munchen will be replaced due the str.strip
    "muenchen": "munich",
    "münchen": "munich",
    "frankfurt": "frankfurt",
    "köln": "cologne",
    "koeln": "cologne",
    "düsseldorf": "dusseldorf",
    "dueseldorf": "dusseldorf",
    "nürnberg": "nuremberg",
    "münster": "munster",
    "frankfurt am main": "frankfurt",
    "würzburg": "wurzburg",
    "lübeck": "lubeck"
})


x = houses.drop("price", axis=1)
y = houses["price"]

#convert categorical variable into dummy/indicator(numerical columns) 
x = pd.get_dummies(x, columns=["city"], dtype=int)

joblib.dump(x.columns.tolist(), "model/columns.pkl")
x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

print(x_train.shape)
print(y_train.shape)


#train our model via the lineare regession algorithm
#P = b + a1*S + a2*R + a3*Y + a4*C1 + .... + a12*C9 
modeltest = LinearRegression()
modeltest.fit(x_train, y_train)

#coefficients of the model
#print("Coefficients:", model.coef_)

#b
#print("Intercept:", model.intercept_)



predictions = modeltest.predict(x_test)
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))

model = LinearRegression()
model.fit(x,y)
#saving this model ai
joblib.dump(model, "model/house_price_model.pkl")



#cleaning process

#1. know the missing values in the dataset
#print(houses.isnull().sum())#(wehn the cellule is null, it means that the value is missing and isnull put true in this cell , otherwise false.and sum will count the number of true in the column)

#2. know the number of duplicated rows in the dataset
#print(houses.duplicated().sum())

#3 count the number of duplicated rows in the dataset
#print(houses.duplicated().sum())
#delete the duplicated rows in the dataset
#houses = houses.drop_duplicates()

#4 convert the (surfaces column to numeric values)
#houses["surface"] = pd.to_numeric(houses["surface"], errors="coerce")

#5 remove the leading and trailing spaces in the city column(juste for the string type)
#houses["city"] = houses["city"].str.strip()

#6 delete the duplicated rows in the dataset (cleaning process)
#houses = houses.drop_duplicates()
