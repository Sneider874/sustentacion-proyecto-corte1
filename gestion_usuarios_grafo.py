import time
from neo4j import GraphDatabase

# --- CONEXIÓN AL ECOSISTEMA ---
URI = "bolt://localhost:7687"
AUTH = ("neo4j", "password123")
driver = GraphDatabase.driver(URI, auth=AUTH)

# --- PARTE B: OPERACIONES CRUD ---
def operacion_upsert_persona(nombre, ciudad, edad):
    query = "MERGE (p:Persona {nombre:$n}) SET p.ciudad=$c, p.edad=$e"
    with driver.session() as s:
        s.run(query, n=nombre, c=ciudad, e=edad)

def crear_relacion_red(p1, p2, año):
    query = "MATCH (a:Persona {nombre:$a}), (b:Persona {nombre:$b}) MERGE (a)-[:CONOCE {desde:$d}]->(b)"
    with driver.session() as s:
        s.run(query, a=p1, b=p2, d=año)

def registrar_compra(persona, producto):
    query = "MATCH (p:Persona {nombre:$n}), (pr:Producto {nombre:$prod}) MERGE (p)-[:COMPRO]->(pr)"
    with driver.session() as s:
        s.run("MERGE (:Producto {nombre:$prod})", prod=producto)
        s.run(query, n=persona, prod=producto)

# --- PARTE C: EVALUACIÓN DE RENDIMIENTO ---
def medir_consulta_simple(nombre):
    inicio = time.time()
    query = "MATCH (p:Persona {nombre:$n}) RETURN p"
    with driver.session() as s:
        s.run(query, n=nombre)
    return time.time() - inicio

def medir_recomendacion_compleja(usuario):
    inicio = time.time()
    query = """
    MATCH (p:Persona {nombre:$n})-[:CONOCE*2]->(sug)-[:COMPRO]->(prod)
    WHERE NOT (p)-[:CONOCE]->(sug) AND sug <> p
    RETURN DISTINCT prod.nombre AS producto
    """
    with driver.session() as s:
        result = s.run(query, n=usuario)
        data = [r['producto'] for r in result]
    return data, (time.time() - inicio)

if __name__ == "__main__":
    print("\n>>> INICIANDO PRUEBAS DE RENDIMIENTO - DATA HUB SYSTEM <<<")
    
    # Datos cambiados: Nombres, Ciudades y Edades nuevas
    usuarios = [
        ("Andrés", "Pereira", 29), 
        ("Marta", "Manizales", 32), 
        ("Diego", "Bucaramanga", 27), 
        ("Lucía", "Santa Marta", 31)
    ]
    
    for n, c, e in usuarios: 
        operacion_upsert_persona(n, c, e)
    
    # Relaciones con nuevos nombres
    crear_relacion_red("Andrés", "Marta", 2019)
    crear_relacion_red("Marta", "Diego", 2021)
    crear_relacion_red("Diego", "Lucía", 2023)
    
    # Compras con nuevos productos
    registrar_compra("Diego", "Cámara Reflex")
    registrar_compra("Lucía", "Silla Ergonómica")

    # Pruebas de tiempo para el primer usuario (Andrés)
    t_simple = medir_consulta_simple("Andrés")
    recs, t_complejo = medir_recomendacion_compleja("Andrés")

    print(f"\n RESULTADOS DE RENDIMIENTO:")
    print(f"   - Consulta Simple (Perfil): {t_simple:.6f} segundos")
    print(f"   - Consulta Compleja (Recomendación): {t_complejo:.6f} segundos")
    print(f"\n PRODUCTOS SUGERIDOS PARA ANDRÉS: {recs}")

    driver.close()