from flask import Flask,render_template,request
import pickle
app=Flask(__name__)

model=pickle.load(open("crop_predictor.sav","rb"))

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict',methods=["POST","GET"])
def predict():
    nitrogen=float(request.form["nitrogen"])
    phosphorous=float(request.form["phosphorous"])
    potassium=float(request.form["potassium"])
    temperature=float(request.form["temperature"])
    humidity=float(request.form["humidity"])
    ph=float(request.form["ph"])
    rainfall=float(request.form["rainfall"])
    result= model.predict([[nitrogen,phosphorous,potassium,temperature,humidity,ph,rainfall]])
    return render_template('index.html',**locals())


if __name__==("__main__"):
    app.run(debug=True)