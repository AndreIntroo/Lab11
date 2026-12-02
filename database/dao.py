from database.DB_connect import DBConnect
from model.stazione import Stazione

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_stazioni():
        """
        restituisce una lista contenente tutte le stazioni memorizzate
        """

        cnx = DBConnect.get_connection()
        if cnx is None:
            return None
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM STAZIONE"
        cursor.execute(query)
        stazioni = []

        for row in cursor:
            s = Stazione(**row)
            stazioni.append(s)
        cursor.close()
        cnx.close()
        return stazioni

    @staticmethod
    def get_tratte_filtrate_anno(anno:int):
        """
        restituisce tuple(id1, id2) per ogni tratta a cuui hanno fatto parte le staioni
        durante un anno
        """
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT DISTINCT id_stazione1, id_stazione2 
                    FROM tratta
                    WHERE anno <= %s"""
        cursor.execute(query,(anno,))

        tratte = []
        for row in cursor:
            tratte.append((row["id_stazione1"], row["id_stazione2"]))
        cursor.close()
        cnx.close()
        return tratte



