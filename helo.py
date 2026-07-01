# Import necessary modules
from flask import app, request, Response
import logging
from datetime import datetime

def setup():
    app = Flask(__name__)
    return app

if __name__ == '__main__':
    app = setup()
    
    # Make an HTTP GET request to "http://localhost:5000/api"
    response = requests.get('http://localhost:5000/api')
    
    try:
        logger.info(f"Got {response.status_code} response")
        data = response.json()
        if 'content' in data:
            print("Response Content:", data['content'])
    except Exception as e:
        logger.error(f"Error making request: {e}")
        raise

if __name__ == '__main__':
    app.run()