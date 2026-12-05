from flask import Flask,jsonify,request
import etlab
import importlib
import math

importlib.reload(etlab)

from etlab import attendance

from flask_cors import CORS

app = Flask(__name__)

CORS(app, origins=["https://wanna-bunk-frontend.onrender.com"], supports_credentials=True)

def calculate_percentage(Attended,total):
        percentage=(Attended/total)*100
        decimal=percentage%1
        if decimal>0.5:
            percentage=math.ceil(percentage)
        else:
            percentage=math.floor(percentage)
        return percentage
global username

@app.route("/login",methods=["POST"])
def login():

    global username,password
    data=request.json["username"]
    passw=request.json["password"]
    username=data
    password=passw

    return  jsonify({"response":True})
@app.route("/attendance",methods=["GET"])
def attendace_display():
    global data
    print(username,password)
    data=attendance(username,password)
    return jsonify(data)
@app.route("/wanna-bunk",methods=["GET"])
def bunk():
    number=int(request.args.get("target_percentage", 75))
    bunking_json=[]
    for i in data:
        attended=i["attended"]
        total_classes=i["total_classes"]
        percentage=calculate_percentage(attended,total_classes)
        count=0
        while percentage>=number:
            count+=1
            total_classes+=1
            percentage=calculate_percentage(attended,total_classes)
        bunking_json.append({
            "subject":i['subject'],
            "can_bunk":count-1 if count>0 else count
        })
    return jsonify(bunking_json)
if __name__=="__main__":
    app.run(debug=True)