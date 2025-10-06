from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/api/v2/users', methods=['GET'])
def get_users_v2():
    return jsonify({
        'data': {
            'users': [],
            'metadata': {
                'total': 0,
                'page': 1,
                'per_page': 20
            }
        },
        'status': 'success'
    })


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"})

@app.route('/api/v2/user/<int:user_id>', methods=['GET'])
def get_user_v2(user_id):
    return jsonify({
        'data': {
            'user': {
                'id': user_id,
                'username': 'example',
                'email': 'user@example.com',
                'created_at': '2025-01-01T00:00:00Z'
            }
        },
        'status': 'success'
    })
