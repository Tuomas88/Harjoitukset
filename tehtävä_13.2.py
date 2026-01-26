from flask import Flask, request
import mysql.connector


app = Flask(__name__)
@app.route('/kenttä/<icao>')

def retrieve_flight_data(icao):


    sql1 = (f"select name, municipality from airport where ident = '{icao}';")
    print(sql1 + "\n")
    cursor_use = connection.cursor()
    cursor_use.execute(sql1)
    result = cursor_use.fetchall()
    if cursor_use.rowcount > 0:
        for line in result:
            name_hold = line[0]
            municipality_hold = line[1]

    return {

        "ICAO": icao,
        "Name": name_hold,
        "Municipality": municipality_hold
    }

connection = mysql.connector.connect(
    host='127.0.0.1',
    port= 3306,
    database='flight_game',
    user='root',
    password='',
    autocommit=True
         )

if __name__ == '__main__':
    app.run(use_reloader=True, host='127.0.0.1', port=3000)