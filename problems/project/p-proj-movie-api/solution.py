from flask import Flask, jsonify, request

app = Flask(__name__)

movies = {}        # id -> {"id": ..., "title": ..., "year": ...}
next_id = 1


# TODO: 實作 POST /movies、GET /movies/<id>、PUT /movies/<id>、DELETE /movies/<id>
