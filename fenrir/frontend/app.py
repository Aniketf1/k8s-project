from flask import Flask, render_template, jsonify
import os   
import requests

app = Flask(__name__)
PORT=os.environ.get('PORT',5000)
API_URL = os.environ.get('API_URL', 'http://localhost:8000/')

@app.route('/')
def index():
    response = requests.get(f'{API_URL}/api/get')
    data=response.json()
    print("data is coming:",data)
    env=dict(os.environ)
    return render_template('index.html', data=data['data'], env=env)

if __name__ == '__main__':
    app.run(debug=True, port=PORT, host='0.0.0.0')

