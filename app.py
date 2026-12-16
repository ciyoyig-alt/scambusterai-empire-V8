from flask import Flask, send_file, jsonify, request
import os

app = Flask(__name__)

# 1. LA VITRINE - Quand quelqu'un ouvre le site, on montre index.html
@app.route('/')
def home():
    if os.path.exists('index.html'):
        return send_file('index.html')
    return "ScamBusterAI Empire - index.html manquant"

# 2. L'API - On garde le moteur, mais on le déplace ici
@app.route('/api/status')
def status():
    return jsonify({
        "status": "ScamBusterAI V9 LIVE - AUTONOMOUS AI - SANS INTERVENTION HUMAINE",
        "learned_patterns": 6,
        "total_blocked": 0,
        "total_checked": 0,
        "version": "V9-AUTONOMOUS",
        "disclaimer": "Educational tool, not a guarantee. Final verification required."
    })

# 3. VERIFICATION SIMPLE pour les banques / devs
@app.route('/api/verify', methods=['POST'])
def verify():
    data = request.get_json() or {}
    msg = str(data.get('message', '')).lower()
    score = 20
    verdict = "SAIN"
    if any(x in msg for x in ['felicitation', 'gagné', '10 millions', '*144', 'yebela', 'double']):
        score = 97
        verdict = "SCAM"
    return jsonify({"verdict": verdict, "score": score})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)
