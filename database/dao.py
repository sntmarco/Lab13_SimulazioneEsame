from database.DB_connect import DBConnect

class DAO:

    @staticmethod
    def query_esempio():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """ SELECT * FROM esempio """

        cursor.execute(query)

        for row in cursor:
            result.append(row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_vertici():
        cnx = DBConnect.get_connection()
        result = []

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
                         select distinct cromosoma
                         from genes_small.gene
                         where cromosoma <> 0 and cromosoma is not null
                         order by cromosoma
                         """
        try:
            cursor.execute(query, )
            for row in cursor:
                vertice = row["cromosoma"]
                result.append(vertice)

        except Exception as e:
            print(f"Errore durante la query get_vertici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result

    @staticmethod
    def get_peso(vertice1, vertice2):
        cnx = DBConnect.get_connection()
        result = 0.0

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """
                                 select sum(correlazione) as peso
                                 from genes_small.interazione
                                 where id_gene1 in (select distinct id
                                                    from genes_small.gene
                                                    where cromosoma <> 0 and cromosoma is not null and cromosoma = %s
                                                    order by id)
                                 and id_gene2 in (select distinct id
                                                  from genes_small.gene
                                                  where cromosoma <> 0 and cromosoma is not null and cromosoma = %s
                                                  and id_gene1 <> id_gene2
                                                  order by id)
                                 order by id_gene1, id_gene2
                                 """
        try:
            cursor.execute(query, (vertice1, vertice2))
            for row in cursor:
                peso = row["peso"]
                result = peso

        except Exception as e:
            print(f"Errore durante la query get_peso: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()
        return result