import os
import requests
from flask import Flask

app = Flask(__name__)

SERVICE_A_URL = os.getenv('SERVICE_A_URL', 'http://service_a:5000/users')

@app.route('/')
def index():
    try:
        response = requests.get(SERVICE_A_URL)
        users = response.json()
        
        html = "<h1>User List from Service A</h1><ul>"
        for user in users:
            html += f"<li>{user['name']} (Active since: {user['active_since']})</li>"
        html += "</ul>"
        
        return html
    except Exception as e:
        return f"Error connecting to Service A: {str(e)}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
