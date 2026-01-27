from flask import Blueprint, request, jsonify
from dotenv import load_dotenv
from function_jwt import write_token, validate_token


routes_auth = Blueprint('routes_auth', __name__)

@routes_auth.route('/login', methods=['POST'])
def login():
    data = request.get_json()

    # should include db logic to validate user
    if data['username'] == 'Bender' and data['password'] == 'Bender':
        data['id'] = 7

        return write_token(data)
    else:
        response = jsonify({'message': 'Wrong username or password'})
        response.status_code = 404

        return response

@routes_auth.route('/verify/token')
def verify_token():

    token = request.headers['Authorization'].split()[1]
    return validate_token(token, output=True)