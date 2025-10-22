from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/<int:numero>')
def factorial(numero):
    factorial = 1
    for i in range(1, numero+1):
        factorial *= i

    if factorial % 2 == 0:
        tipo = "par"
    else:
        tipo = "impar"

    return jsonify({
        "numero": numero,
        "factorial": factorial,
        "tipo": tipo
    })

if __name__ == '__main__':
    app.run(debug=True)