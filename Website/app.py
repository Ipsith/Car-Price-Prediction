from flask import Flask, render_template, request
import pickle

app = Flask(__name__)
pip install scikit-learn

def prediction(list):
    filename = 'model/predictor.pickle'
    with open(filename, 'rb') as file:
        model = pickle.load(file)
    pred_value = model.predict([list])
    return pred_value


@app.route('/', methods=['POST', 'GET'])
def index():
    pred = 0
    if request.method == 'POST':
        brand = request.form['brand']
        year = request.form['year']
        km_driven = request.form['km_driven']
        mileage = request.form['mileage']
        engine = request.form['engine']
        max_power = request.form['max_power']
        seller_type = request.form['seller_type']
        owner = request.form['owner']
        fuel = request.form['fuel']
        manual = request.form.getlist('manual')
        Automatic = request.form.getlist('Automatic')

        feature_list = []
        feature_list.append(int(year))
        feature_list.append(int(km_driven))
        feature_list.append(float(mileage))
        feature_list.append(float(engine))
        feature_list.append(float(max_power))
        feature_list.append(len(manual))
        feature_list.append(len(Automatic))
        feature_list.append(int(fuel))
        feature_list.append(int(seller_type))
        feature_list.append(int(owner))
        feature_list.append(int(brand))

        import numpy as np
        input_data = np.array([feature_list])

        pred = prediction(feature_list)*360.98
        pred = np.round(pred[0])

    return render_template("index.html", pred=pred)


if __name__ == '__main__':
    app.run(debug=True)
