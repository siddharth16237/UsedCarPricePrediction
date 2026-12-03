from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

model = joblib.load('model.pkl')
preprocessor = joblib.load('preprocessor.pkl')

df = pd.read_csv('UsedCarPricePrediction.csv')
df['Brand'] = df['Name'].str.split().str[0]

select_fields = {
    'Location': sorted(df['Location'].dropna().unique().tolist()),
    'Fuel_Type': sorted(df['Fuel_Type'].dropna().unique().tolist()),
    'Transmission': sorted(df['Transmission'].dropna().unique().tolist()),
    'Owner_Type': sorted(df['Owner_Type'].dropna().unique().tolist()),
    'Brand': sorted(df['Brand'].dropna().unique().tolist()),
}

input_fields = ['Year', 'Kilometers_Driven', 'Mileage', 'Engine', 'Power', 'Seats']

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    if request.method == 'POST':
        data = {}

        for field in select_fields:
            data[field] = [request.form[field]]

        for field in input_fields:
            data[field] = [float(request.form[field])]

        row_df = pd.DataFrame(data)
        transformed = preprocessor.transform(row_df)
        prediction = round(float(model.predict(transformed)[0]), 2)

    return render_template('index.html', select_fields=select_fields, input_fields=input_fields, prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)