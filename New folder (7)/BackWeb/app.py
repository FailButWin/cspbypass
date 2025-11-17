
from flask import Flask, render_template, request
import os, requests, re
from urllib.parse import urlparse
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

from flask_wtf import FlaskForm, CSRFProtect
from wtforms import SubmitField

app = Flask(__name__)
app.secret_key = os.environ['SecretKey']
csrf = CSRFProtect(app)
flagValue = os.environ['Flag']

class MyForm(FlaskForm):
    submit = SubmitField('Submit')

used_tokens = set()

def check_ip_regex(address):
    try:
        
        url_regex = re.compile(
            r'^https?:\/\/'                    
            r'(([^:@\/\s]+):([^:@\/\s]+)@)?'  
            r'([0-9]{1,3}(?:\.[0-9]{1,3}){3})' 
            r'(:\d+)?'                         
            r'(\/[^\s]*)?$'                    
        )

        match = url_regex.match(address)
        if not match:
            return 1

        hostname = match.group(4)  

        
        if hostname == "192.168.23.2":
            return 0
        else:
            return 1

    except Exception:
        return 2

@app.after_request
def set_csp(response):
    
    response.headers["Content-Security-Policy"] = (
    "script-src 'none'; "
    "style-src 'self' 'unsafe-inline'; "
    "font-src 'self' data:; "
    "connect-src 'self' ws://192.168.23.2 wss://192.168.23.2; "
    "media-src 'self' data:; "
    "object-src 'none'; "
    "frame-src 'self'; "
    "worker-src 'self' blob:; "
    "form-action 'self'; "
    "base-uri 'self'; "
    "frame-ancestors 'none'; "
)
    return response

@app.route("/", methods=["GET"])
def main():
    return render_template("index.html")

@app.route("/secret", methods=["GET", "POST"])
def secret():
    form = MyForm()
    if request.method == "GET":
        text = request.args.get('text') if request.args.get('text') is not None else False
        return render_template("secret.html", csrf=form.csrf_token, submit=form.submit, text=text)
    elif request.method == "POST":
        csrf_token = request.form['token']
        if csrf_token in used_tokens:
            return "Token already used!", 403
        used_tokens.add(csrf_token)
        return "45564344414a4b4348415354454d4246495159534b4f425845564344414a4b43475537513d3d3d3d"

@app.route("/flag", methods=["GET"])
def flag():
    form = MyForm()
    return render_template("flag.html", csrf=form.csrf_token, submit=form.submit)

@app.route("/sendFlag", methods=["GET"])
def sendFlag():
    csrf_token = request.args.get('token')
    if csrf_token in used_tokens:
        return "Token already used!", 403
    used_tokens.add(csrf_token)
    address = str(request.args.get('address'))
    result = check_ip_regex(address)
    if result == 0:
        session = requests.Session()
        retry = Retry(total=1, backoff_factor=0.1, status_forcelist=[500, 502, 503, 504, 403, 401])
        adapter = HTTPAdapter(max_retries=retry)
        session.mount('http://', adapter)
        session.mount('https://', adapter)

        
        parsed = urlparse(address)
        if parsed.query:
            target_url = f"{address}&flag={str(flagValue)}"
        else:
            target_url = f"{address}?flag={str(flagValue)}"

        try:
            r = session.get(target_url, allow_redirects=False, verify=False)
        except:
            return "No request:("
        if len(r.content) > 30000:
            return "Too large"
        return "Form submitted!"
    elif result == 1:
        return "Nope!"
    else:
        return "Error checking"

    
if __name__ == "__main__":
    app.run(debug=True, host=os.environ['IP'], port=os.environ['PORT'])