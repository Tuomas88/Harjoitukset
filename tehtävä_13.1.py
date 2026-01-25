from flask import Flask, request

def check_if_prime (x):

    if x <= 1:
        return False
    if x <= 3:
        return True
    if x % 2 == 0:
        return False

    i = 3
    while i * i <= x:
        if x % i == 0:
            return False
        i += 2
    return True

app = Flask(__name__)
@app.route('/alkuluku/<int:luku>')
def alkuluku(luku):

    truth_of_matter = check_if_prime(luku)

    return {
        "Number": luku,
        "isPrime": truth_of_matter
    }
if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)