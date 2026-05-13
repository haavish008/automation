from flask import Flask, render_template, request, send_file
from scraper.extractor import extract_data
import pandas as pd
import re

app = Flask(__name__)

latest_results = {}

# HOME PAGE
@app.route('/')
def home():

    return render_template('index.html')


# EXTRACTION ROUTE
@app.route('/extract', methods=['POST'])
def extract():

    global latest_results

    url = request.form['url']

    results = extract_data(url)

    latest_results = results

    return render_template(

        'result.html',

        emails=results['emails'],
        prices=results['prices'],
        phones=results['phones'],

        urls=results['urls'],
        ip_addresses=results['ip_addresses'],
        dates=results['dates'],
        hashtags=results['hashtags'],
        usernames=results['usernames'],

        raw_text=results['raw_text'],

        total_characters=results['total_characters'],
        total_tokens=results['total_tokens'],

        accepted_count=results['accepted_count'],
        rejected_count=results['rejected_count'],

        rejected_tokens=results['rejected_tokens']
    )


# DFA / NFA STRING VALIDATION
@app.route('/validate', methods=['POST'])
def validate():

    test_string = request.form['test_string']

    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}'

    price_pattern = r'[£₹$]\s?\d+\.\d{2}'

    phone_pattern = r'(?:\+91[\-\s]?)?[6-9]\d{9}'

    steps = []

    # EMAIL VALIDATION

    if re.fullmatch(email_pattern, test_string):

        result = "ACCEPT STATE ✅ (Valid Email Token)"

        steps = [
            "Step 1 → Read username",
            "Step 2 → Detect @ symbol",
            "Step 3 → Read domain name",
            "Step 4 → Detect domain extension",
            "Step 5 → Move to ACCEPT STATE"
        ]

    # PRICE VALIDATION

    elif re.fullmatch(price_pattern, test_string):

        result = "ACCEPT STATE ✅ (Valid Price Token)"

        steps = [
            "Step 1 → Detect currency symbol",
            "Step 2 → Read numeric digits",
            "Step 3 → Detect decimal value",
            "Step 4 → Pattern validation successful",
            "Step 5 → Move to ACCEPT STATE"
        ]

    # PHONE VALIDATION

    elif re.fullmatch(phone_pattern, test_string):

        result = "ACCEPT STATE ✅ (Valid Phone Token)"

        steps = [
            "Step 1 → Read numeric input",
            "Step 2 → Validate phone length",
            "Step 3 → Validate starting digits",
            "Step 4 → Pattern validation successful",
            "Step 5 → Move to ACCEPT STATE"
        ]

    # REJECT STATE

    else:

        result = "REJECT STATE ❌ (Invalid Token)"

        steps = [
            "Step 1 → Read input characters",
            "Step 2 → Regex pattern mismatch detected",
            "Step 3 → Validation failed",
            "Step 4 → Move to REJECT STATE"
        ]

    return render_template(

        'validate.html',

        test_string=test_string,
        result=result,
        steps=steps
    )


# CSV DOWNLOAD
@app.route('/download')
def download():

    global latest_results

    data = {

        "Emails": latest_results.get('emails', []),

        "Prices": latest_results.get('prices', []),

        "Phones": latest_results.get('phones', []),

        "URLs": latest_results.get('urls', []),

        "IP Addresses": latest_results.get('ip_addresses', []),

        "Dates": latest_results.get('dates', []),

        "Hashtags": latest_results.get('hashtags', []),

        "Usernames": latest_results.get('usernames', [])
    }

    max_len = max(len(v) for v in data.values())

    for key in data:

        while len(data[key]) < max_len:

            data[key].append("")

    df = pd.DataFrame(data)

    file_path = "extracted_data.csv"

    df.to_csv(file_path, index=False)

    return send_file(
        file_path,
        as_attachment=True
    )


# MAIN
if __name__ == '__main__':

    app.run(debug=True, port=8000)