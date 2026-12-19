from flask import Flask, jsonify, request

app = Flask(__name__)

movies = {}
next_id = 1


def parse_body():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return None
    title, year = data.get("title"), data.get("year")
    if not isinstance(title, str) or not title.strip():
        return None
    if not isinstance(year, int) or isinstance(year, bool):
        return None
    return title, year


def bad_request():
    return jsonify({"error": "bad request"}), 400


def not_found():
    return jsonify({"error": "not found"}), 404


@app.post("/movies")
def create_movie():
    global next_id
    body = parse_body()
    if body is None:
        return bad_request()
    movie = {"id": next_id, "title": body[0], "year": body[1]}
    movies[next_id] = movie
    next_id += 1
    return jsonify(movie), 201


@app.get("/movies/<int:movie_id>")
def get_movie(movie_id):
    if movie_id not in movies:
        return not_found()
    return jsonify(movies[movie_id])


@app.put("/movies/<int:movie_id>")
def replace_movie(movie_id):
    if movie_id not in movies:
        return not_found()
    body = parse_body()
    if body is None:
        return bad_request()
    movies[movie_id] = {"id": movie_id, "title": body[0], "year": body[1]}
    return jsonify(movies[movie_id])


@app.delete("/movies/<int:movie_id>")
def delete_movie(movie_id):
    if movie_id not in movies:
        return not_found()
    del movies[movie_id]
    return "", 204
