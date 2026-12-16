ffrom flask import Flask, send_file, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/api/status')
def status():
    return jsonify({
        "status": "ScamBusterAI V10 B2B LIVE",
        "target": "BANKS_AND_FINTECHS",
        "learned_patterns": 6,
        "version": "V10-B2B",
        "endpoints": ["/api/verify", "/api/status"]
    })

@app.route('/api/verify', methods=['POST'])
def verify():
    data = request.get_json(force=True, silent=True) or {}
    msg = str(data.get('message', '')).lower()
    score = 15
    verdict = "SAIN"
    action = "ALLOW"
    reason = "Aucun pattern de fraude détecté"
    if any(x in msg for x in ['felicitation', 'gagné', '10 millions', '*144', 'yebela', 'double', '144#']):
        score = 97
        verdict = "SCAM"
        action = "BLOCK"
        reason = "Faux dépannage + USSD / Promesse gain"
    elif 'http' in msg and 'gratuit' in msg:
        score = 75
        verdict = "SUSPECT"
        action = "REVIEW"
        reason = "Lien suspect + promesse gratuite"
    return jsonify({
        "verdict": verdict,
        "score": score,
        "action": action,
        "reason": reason,
        "bank": data.get('bank', 'N/A'),
        "phone": data.get('phone', 'N/A')
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)rom flask import Flask, send_file, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return send_file('index.html')

@app.route('/api/status')
def status():
    return jsonify({
        "status": "ScamBusterAI V10 B2B LIVE",
        "target": "BANKS_AND_FINTECHS",
        "learned_patterns": 6,
        "version": "V10-B2B",
        "endpoints": ["/api/verify", "/api/status"]
    })

@app.route('/api/verify', methods=['POST'])
def verify():
    data = request.get_json(force=True, silent=True) or {}
    msg = str(data.get('message', '')).lower()
    score = 15
    verdict = "SAIN"
    action = "ALLOW"
    reason = "Aucun pattern de fraude détecté"
    if any(x in msg for x in ['felicitation', 'gagné', '10 millions', '*144', 'yebela', 'double', '144#']):
        score = 97
        verdict = "SCAM"
        action = "BLOCK"
        reason = "Faux dépannage + USSD / Promesse gain"
    elif 'http' in msg and 'gratuit' in msg:
        score = 75
        verdict = "SUSPECT"
        action = "REVIEW"
        reason = "Lien suspect + promesse gratuite"
    return jsonify({
        "verdict": verdict,
        "score": score,
        "action": action,
        "reason": reason,
        "bank": data.get('bank', 'N/A'),
        "phone": data.get('phone', 'N/A')
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
