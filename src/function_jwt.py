from codecs import getencoder

from jwt import decode, encode, exceptions
from os import getenv
from flask import jsonify
from datetime import datetime, timedelta, timezone

def write_token(data:dict):

    token = encode(payload={**data, 'exp':datetime.now(tz=timezone.utc) + timedelta(days=1)}, key=getenv("JWT_SECRET"), algorithm="HS256")

    return token.encode('UTF-8')

def validate_token(token, output=False):
    try:
        if output:
            return decode(token, key=getenv("JWT_SECRET"), algorithms=["HS256"])
        decode(token, key=getenv("JWT_SECRET"), algorithms=["HS256"])
    except exceptions.DecodeError:
        response = jsonify({"message": "Token invalid"})
        response.status_code = 401
        return response
    except exceptions.ExpiredSignatureError as e:

        response = jsonify({"message": "Token invalid"})
        response.status_code = 401
        return response