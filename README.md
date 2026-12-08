# house price predection
### video Demo : ( presentation video url)
### Descriptipn : 

#### Project Oevrview 

House price predection ( germany) is a web application that uses Machine learning to estimate residential property prices in germany .
This project was developes as my final project for harvard University's CS50x : introduction to computer science.

The main goal of a project is to combine python , data processing and machine learning into a web application. 

this web application predict a house price in germany using the information such as the numbers of rooms , the surface , construction year and the city . The application then uses a trained Machine Learning model to generate an estimated price in euros.

The project was built using Python, Flask, pandas, scikit-learn, HTML, and CSS. It includes a data processing and model training component, a Flask backend, and a responsive website that allows users to interact with the prediction model.


#### HOW THE APPLICATION WORKS 

The application contains three main pages.

The Home Page introduces the project and provides navigation to the prediction tool. It includes a modern interface with a background image, navigation links, and a button that directs users to the prediction form.

The Prediction Page contains a form where users can enter the characteristics of a property. The required information includes:

Surface area in square meters

Number of rooms

Construction year

City in Germany

After completing the form, the user clicks the prediction button. The information is sent to the Flask backend using an HTTP POST request.

The backend processes the submitted values, converts the city into numerical features, and sends the prepared data to the trained Machine Learning model.

The Results Page displays the estimated property price, the price per square meter, and an overview of the submitted property characteristics. 

#### MACHINE LEARNING MODEL :

i chose the lineare Regression algorithm from schikit-learn to predict house prices.

the dataset is stored in houses.csv file and contains 1000 fictional houses from 18 german cities. Each house has five attributes (surface , rooms , year , price)

before training the model i used some cleaning process such as removing the rows with missing values with dropna() and i standardize city names .

the training process has two main steps :

1.model evaluation : the dataset is devided into 80% training data and 20% tresting data using train_test_split(). 

2.Final model training : After evaluating the model , a new Lineare Regression model is trained on 100% of the cleaned dataset and then saved as house_price_model.pkl using joblib and is used by the flask application to predict house prices.



#### Project files 

The project is organized into several files and folders .

.app.py : run the flask application , handels user requests , prepares input , and display predictions

.train.py : cleans , trains, evaluates the data using the lineare regression and then save the model .

.predict.py : used to test the trained model

.data/houses.csv: Contains the synthetic housing dataset.

.model/house_price_model.pkl: Stores the trained Linear Regression model.

.model/columns.pkl: Stores the input column names used during training.

.templates/index.html: Defines the home page.

.templates/prediction.html: Contains the house information form.

.templates/result.html: Displays the estimated price and property overview.

.static/style.css: Styles the home page.

.static/style1.css: Styles the prediction page.

.static/result.css: Styles the result dashboard.

.static/images/house.jpg: Contains the background image used on the website.

#### Design choices

I chose flask because it allows me to connect Python code with HTML pages. It also makes it possible to use my trained Machine Learning model inside a web application . 

I decided to keep the training process separate from the Flask application . This means the model does not need to be trained again every time a user requests a prediction . 

For the website design, I used a dark blue and turquoise color scheme. I wanted the interface to be simple, modern, and easy to use . 

The result page displays the estimated price clearly, followed by the property characteristics and price per square meter.

#### Limitation and future improvements

The main limitaion of the project is the dataset . Since the houses data is sythetic the model cannot be considered a reliable tool for estimating actual property prices in germany. 

In the future , i would like to improce the application by using a resl housing data and adding more characteristics such as property condition , energy coast ....

I would also like to compare Linear regression with other algorithms, such as Random rorest, to see whether they can improve prediction accuracy.


#### conclusion :

This project helped me understand how machine learning can be used in a web application.

I learned how to prepare a dataset, train and evaluate a model, save it, and connect it to flask . 

It was also an opportunity to practice Python, HTML, and CSS while building a complete application that users can interact with . 