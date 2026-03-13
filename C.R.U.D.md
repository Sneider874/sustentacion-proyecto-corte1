# OPERACIONES CRUD - MOTOR DE RECOMENDACIONES (CYPHER & NEO4J)


## 1. CREATE / UPSERT 
*Basado en la función Python: `operacion_upsert_persona(nombre, ciudad, edad)`*

```cypher
// Crear o actualizar una Persona
MERGE (p:Persona {nombre: 'Andrés'}) 
SET p.ciudad = 'Pereira', p.edad = 29
RETURN p;

// Crear un Producto base
MERGE (pr:Producto {nombre: 'Cámara Reflex'})
RETURN pr;
2. CREATE RELATIONSHIPS (Vínculos de Red Social y Actividad Comercial)
Basado en las funciones: crear_relacion_red() y registrar_compra()

Cypher
// Establecer vínculo de amistad (CONOCE)
MATCH (a:Persona {nombre: 'Andrés'}), (b:Persona {nombre: 'Marta'})
MERGE (a)-[:CONOCE {desde: 2019}]->(b)
RETURN a, b;

// Registrar una compra (COMPRO)
MATCH (p:Persona {nombre: 'Diego'}), (prod:Producto {nombre: 'Cámara Reflex'})
MERGE (p)-[:COMPRO]->(prod)
RETURN p, prod;
3. READ (Consultas de Datos y Lógica de Recomendación)
Basado en las funciones: medir_consulta_simple() y medir_recomendacion_compleja()

Cypher
// Consulta Simple: Ver perfil de usuario
MATCH (u:Persona {nombre: 'Andrés'}) 
RETURN u.nombre, u.ciudad, u.edad;

// Consulta Compleja: Motor de Recomendación (Amigos de mis amigos)
// Busca productos que compraron conocidos de mis conocidos que yo no he comprado
MATCH (p:Persona {nombre: 'Andrés'})-[:CONOCE*2]->(sug)-[:COMPRO]->(prod)
WHERE NOT (p)-[:CONOCE]->(sug) AND sug <> p
RETURN DISTINCT prod.nombre AS Producto_Sugerido;
4. UPDATE (Actualización de Atributos)
Operación de mantenimiento para datos dinámicos

Cypher
// Modificar ciudad por mudanza
MATCH (p:Persona {nombre: 'Andrés'})
SET p.ciudad = 'Manizales'
RETURN p.nombre, p.ciudad;
5. DELETE (Borrado de Datos)
Gestión de limpieza y baja de usuarios

Cypher
// Eliminar solo la relación de amistad entre dos personas
MATCH (a:Persona {nombre: 'Andrés'})-[r:CONOCE]->(b:Persona {nombre: 'Marta'})
DELETE r;

// Eliminar a una persona por completo (DETACH elimina primero sus relaciones)
MATCH (p:Persona {nombre: 'Andrés'})
DETACH DELETE p;

// Eliminar un producto del catálogo
MATCH (pr:Producto {nombre: 'Cámara Reflex'})
DETACH DELETE pr;