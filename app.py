from flask import Flask, request
import csv
import json

app = Flask(__name__)

def my_program(type, value):
    with open("imdb-movie-data.csv", newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        table = list(reader)

    header = table[0]
    index = header.index(type)
    result = []

    for line in table[1:]:  # sauter l'en-tête
        if value.lower() in line[index].lower():
            film = dict(zip(header, line))
            result.append(film)

    return result
@app.route('/<genre>', methods=["GET"])
def genre_route(genre):
    result = my_program("Genre", genre)
    return json.dumps(result, indent=2)

@app.route('/', methods=["GET"])
def controller():
    param = request.args.get('genre')
    if param:
        result = my_program("Genre", param)
        return json.dumps(result, indent=2)
    else:
        return json.dumps({"error": "Missing 'genre' parameter"}, indent=2)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=8080)
