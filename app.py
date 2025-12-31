from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model, column_trans = joblib.load('house_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
    
        area = float(request.form['area'])
        bedrooms = float(request.form['bedrooms'])
        location = request.form['location']

        
        input_df = pd.DataFrame([{
            'Area': area,
            'Bedrooms': bedrooms,
            'Location': location
        }])

        
        input_encoded = column_trans.transform(input_df)

        
        prediction = model.predict(input_encoded)[0]
        price_rupees = f"₹{prediction:,.2f}"

        return render_template(
            'index.html',
            prediction_text=f"Predicted Price: {price_rupees}",
            user_location=location
        )

    except Exception as e:
        
        return render_template('index.html', prediction_text=f"Error: {str(e)}", user_location=None)

if __name__ == '__main__':
    app.run(debug=True)
