import requests
import xml.etree.ElementTree as ET
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    try:
        response = requests.get('https://static.cricinfo.com/rss/livescores.xml')
        response.raise_for_status()  # Raise an exception for bad status codes
        root = ET.fromstring(response.content)
        matches = []
        for item in root.findall('./channel/item'):
            title = item.find('title').text
            link = item.find('link').text
            matches.append({'title': title, 'link': link})
        return render_template('index.html', matches=matches)
    except requests.exceptions.RequestException as e:
        return f"Error fetching data: {e}"
    except ET.ParseError as e:
        return f"Error parsing XML: {e}"

if __name__ == '__main__':
    app.run(debug=True)
