import mysql.connector
from geopy.distance import geodesic


def retrieve_lats_longs(tunnus1, tunnus2):

    latitudes = []
    longitudes = []

    sql1 = (f"select latitude_deg, longitude_deg from airport where ident = '{tunnus1}';")
    print(sql1 + "\n")
    cursor_use = connection.cursor()
    cursor_use.execute(sql1)
    result = cursor_use.fetchall()
    if cursor_use.rowcount >0 :
        for line in result:
            latitudes.append(line[0])
            longitudes.append(line[1])
            print(latitudes)
            print(longitudes)

    sql2 = (f"select latitude_deg, longitude_deg from airport where ident = '{tunnus2}';")
    print(sql2 + "\n")
    cursor_use2 = connection.cursor()
    cursor_use2.execute(sql2)
    result2 = cursor_use.fetchall()
    if cursor_use.rowcount > 0:
        for line2 in result2:
            latitudes.append(line2[0])
            longitudes.append(line2[1])
            print(latitudes)
            print(longitudes)

    location_x = (latitudes[0], longitudes[0])
    location_y = (latitudes[1], longitudes[1])

    print("\nEtäisyys on " + str(round(geodesic(location_x, location_y).km, 2)) + " kilometriä linnuntietä.")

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

icao1 = input("Ilmoita 1. ICAO tunnus: ")
icao2 = input("Ilmoita 2. ICAO tunnus: ")
retrieve_lats_longs(icao1, icao2)