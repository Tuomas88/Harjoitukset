import mysql.connector

def retrieve_airport(icao):
    sql = f"SELECT Name, Municipality FROM Airport where ident ='{icao}'"
    print(sql)
    cursor_use = connection.cursor()
    cursor_use.execute(sql)
    result = cursor_use.fetchall()
    if cursor_use.rowcount >0 :
        for line in result:
            print(line[0] + "\n" + line[1])
    return

# Pääohjelma
connection = mysql.connector.connect(
         host='127.0.0.1',
         port= 3306,
         database='flight_game',
         user='root',
         password='',
         autocommit=True
         )

icao1 = input("Ilmoita lentokentän tunnus: ")
retrieve_airport(icao1)