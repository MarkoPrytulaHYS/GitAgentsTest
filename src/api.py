from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify({"users": []})


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"})

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    stats = calculate_user_stats()
    return jsonify({
        'total_users': stats['total'],
        'active_users': stats['active'],
        'growth_rate': stats['growth']
    })

def calculate_user_stats():
    return {
        'total': 1000,
        'active': 750,
        'growth': 15.5
    }
