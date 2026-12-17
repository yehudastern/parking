"""The parking service: GET /fee?minutes=135"""

from flask import Flask, request

from parking import fee

app = Flask(__name__)


@app.get("/fee")
def get_fee():
    return {"fee": fee(int(request.args["minutes"]))}
