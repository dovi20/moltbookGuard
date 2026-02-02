from flask import Flask, request, jsonify
from firewall import ContentFirewall

app = Flask(__name__)
firewall = ContentFirewall()

@app.route('/scan', methods=['POST'])
def scan_content():
    data = request.json
    
    if not data or 'content' not in data:
        return jsonify({"error": "Missing 'content' field"}), 400
        
    content = data['content']
    result = firewall.scan(content)
    
    return jsonify({
        "success": True,
        "input_length": len(content),
        "result": result
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "live", "version": "1.0.0"})

if __name__ == '__main__':
    print("🛡️ AgentGuard API running on http://localhost:5000")
    app.run(port=5000, debug=True)
