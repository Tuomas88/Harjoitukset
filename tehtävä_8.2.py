import mysql.connector

def retrieve_country_info(tunnus):
    sql = (f"select type, count(*) as lukumäärä from airport where iso_country = '{tunnus}' group by type " +
           "order by lukumäärä;")
    print(sql + "\n")
    cursor_use = connection.cursor()
    cursor_use.execute(sql)
    result = cursor_use.fetchall()
    if cursor_use.rowcount >0 :
        for line in result:
            print(str(line[0]) + "\n" + str(line[1]) + " kappaletta\n")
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

maatunnus = input("Ilmoita maatunnus: ")
retrieve_country_info(maatunnus)