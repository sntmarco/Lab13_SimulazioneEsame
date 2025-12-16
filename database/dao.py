from database.DB_connect import DBConnect
from model.geni import Geni
from model.interazione import Interazione

class DAO:

    @staticmethod
    def get_geni():
        conn = DBConnect.get_connection()
        if conn is None:
            print("❌ Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT DISTINCT id, cromosoma FROM `gene` ORDER BY id """
        cursor.execute(query)

        for row in cursor:
            geni = Geni(
                id=row["id"],
                cromosoma=row["cromosoma"]
            )
            result.append(geni)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_correlazione_geni():
        conn = DBConnect.get_connection()
        if conn is None:
            print("❌ Errore di connessione al database")
            return None

        result = []
        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT g1.cromosoma AS cromosoma1, g2.cromosoma AS cromosoma2, i.id_gene1, i.id_gene2, sum(i.correlazione) AS SommaCorrelazione
                   FROM gene g1, gene g2, interazione i
                   WHERE i.id_gene1 = g1.id AND i.id_gene2 = g2.id 
                         AND g1.cromosoma <> 0 AND g2.cromosoma <> 0 
                         AND g1.cromosoma <> g2.cromosoma
                   GROUP BY g1.cromosoma, g2.cromosoma
                   ORDER BY i.id_gene1, i.id_gene2;
                """
        cursor.execute(query)

        for row in cursor:
            interazioni = Interazione(
                cromosoma1=row["cromosoma1"],
                cromosoma2=row["cromosoma2"],
                id_gene1=row["id_gene1"],
                id_gene2=row["id_gene2"],
                somma_correlazione = row["SommaCorrelazione"]
            )
            result.append(interazioni)

        cursor.close()
        conn.close()
        return result