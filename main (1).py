from flask import Flask, jsonify, request
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

mbank = {}
@app.route('/')
def main():
    return '<h1>HELLO AIT !!!</h1>'

@app.route('/kosh')
def addClient():
    telnumber = request.args.get('telnumber')
    amount = int(request.args.get('amount'))
    mbank[telnumber] = amount
    return getMbank()

def changeBalance(telnumber, amount):
    if telnumber in mbank:
        mbank[telnumber] += amount
        return f'changed balance {telnumber}, final amount is {mbank[telnumber]}'
    return f'there is no client like {telnumber}'

@app.route('/kotor')
def transfer():
    from_tel = request.args.get('from')
    to_tel = request.args.get('to')
    amount = int(request.args.get('amount'))
    if from_tel in mbank and to_tel in mbank:
        changeBalance(from_tel, -amount)
        changeBalance(to_tel, amount)
        return f'successfully transferred from {from_tel} to {to_tel}'
    else:
        return 'Didnt do anything'

@app.route('/kancha')
def getMbank():
    return jsonify(mbank)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)