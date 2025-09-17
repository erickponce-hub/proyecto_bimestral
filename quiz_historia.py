def quiz_informatica():
    """Quiz de histórico con 20 preguntas"""
    
print("Bienvenid@ al quiz histórico acerca de la Independencia de México.")
print("Responde las siguientes preguntas para evaluar tu conocimiento acerca de este tema.")

# Preguntas y respuestas del quiz - Antecedentes
print("Empezemos por las preguntas acerca de los antecedentes de la independecnia de México.")
print("-"*50)
preguntas = [
    {
        "pregunta": "1. ¿Cuál de estos es un factor interno que propicio la independencia de México",
        "opciones": ["A) Las Reformas Borbónicas", "B) El crecimiento de la minería en la Nueva España", "C) La construcción de caminos y obras públicas", "D) El desarrollo del comercio interno entre ciudades novohispanas"],
        "respuesta_correcta": "A"
    },
    {
        "pregunta": "2. ¿Cuál de estos es un factor externo que impulsó el inicio del movimiento de independencia de México",
        "opciones": ["A) Los conflictos entre Portugal y España por control de Sudamérica", "B) Guerras internas en el Imperio Otomano", "C) La invasión francesa a España", "D) La independencia de Paraguay"],
        "respuesta_correcta": "B"      
    },
    {
        "pregunta": "3. ¿De cuántas etapas se considera que consta el movimiento de independencia de México?",
        "opciones": ["A) Una", "B) Dos", "C) Tres", "D) Cuatro"],
        "respuesta_correcta": "D"
    },
    {
        "pregunta": "4. ¿Cómo se les llama a los descendientes de españoles nacidos en América",
        "opciones": ["A) Mestizo", "B) Mulato", "C) Castizo", "D) Indio"],
        "respuesta_correcta": "C"
    }
]

# Preguntas y respuestas del quiz - Primera Etapa
print("Sigamos con las preguntas de la primera etapa del movimiento.")
print("-"*50)
preguntas = [
    {
        "pregunta": "5. ¿De qué año a qué año va esta etapa?",
        "opciones": ["A) 1810 - 1812", "B) 1810- 1811", "C) 1811 - 1813", "D) 1811 - 1812"],
        "respuesta_correcta": "B"
    },
    {
        "pregunta": "6. ¿Cómo se llamaban las juntas que tenían generales, eclesiásticos y políticos para planear el movimiento?",
        "opciones": ["A) Conspiraciones Mexicanas", "B) Juntas Rebeldes", "C) Conspiración de Querétaro", "D) Reuniones liberales"],
        "respuesta_correcta": "C"
    },
    {
        "pregunta": "7. ¿Cuándo Miguel Hidalgo realizó el famoso Grito de Dolores?",
        "opciones": ["A) 15 de septiembre de 1810", "B) 16 de diciembre de 1810", "C) 16 de septiembre de 1810", "D) 15 de septiembre de 1811"],
        "respuesta_correcta": "C"
    },
    {
        "pregunta": "8. ¿Cómo se llamó el periódico que fundó Miguel Hidalgo que sirvió como medio de propagación de las ideas independentistas?",
        "opciones": ["A) El diario mexicano", "B) El libertador", "C) El camino de la libertad", "D) El despertador americano"],
        "respuesta_correcta": "D"
    }
]

# Preguntas y respuestas del quiz - Segunda Etapa
print("Ahora responde las preguntas referentes a la segunda etapa del movimiento.")
print("-"*50)
preguntas = [
    {
        "pregunta": "9. ¿Quién es el personaje principal de la segunda etapa del movimiento independentista?",
        "opciones": ["A) José María Morelos y Pavón", "B) Miguel Hidalgo y Costilla", "C) Ignacio Allende", "D) Josefa Ortiz de Domínguez"],
        "respuesta_correcta": "A"
    },
    {
        "pregunta": "10. ¿Cómo se llamó el famoso documento escrito por Morelos con el cual iniciaron los trabajos del Congreso de Chilpancingo?",
        "opciones": ["A) Decreto por la libertad americana", "B) Sentimientos de la Nación", "C) Constitución de Apatzingán", "D) Constitución de Cádiz"],
        "respuesta_correcta": "B"
    },
    {
        "pregunta": "11. ¿Cuándo se promulgó la Constitución de Apatzingán?",
        "opciones": ["A) 20 de septiembre de 1813", "B) 22 de octubre de 1813", "C) 15 de septiembre de 1814", "D) 22 de octubre de 1814"],
        "respuesta_correcta": "D"
    },
    {
        "pregunta": "12. ¿Qué sucedió el 22 de diciembre de 1815?",
        "opciones": ["A) Convocatoria para el Congreso de Chilpancingo", "B) Toma de Acapulco", "C) Fusilamiento de José María Morelos y Pavón", "D) Promulgación de la Constitución de Cádiz"],
        "respuesta_correcta": "C"
    }
]

# Preguntas y respuestas del quiz - Tercera Etapa
print("En este segmento responderás preguntas acerca de la tercera etapa del movimiento.")
print("-"*50)
preguntas = [
    {
        "pregunta": "13. ¿Cómo se le conoce a la tercera etapa del movimiento?",
        "opciones": ["A) Organización", "B) Resistencia", "C) Defensa", "D) Guerrillas"],
        "respuesta_correcta": "B"
    },
    {
        "pregunta": "14. Con la muerte de Morelos, el liderazgo independentista se divide en varios generales, entre los que destacan 3 de ellos. ¿Quiénes son?",
        "opciones": ["A) Nicolás Bravo, Guadalupe Victoria y Vicente Guerrero", "B) Jose María Morelos y Pavón, Ignacio Allende y Juan Aldama", "C) José Mariano Jiménez, Miguel Hidalgo y Costilla y Francisco Javier Mina", "D) Leona Vicario, José María Liceaga y Hermenegildo Galeana"],
        "respuesta_correcta": "A"
    },
    {
        "pregunta": "15. Francisco Javier Mina, un general español partícipe en la guerra española contra Napoleón desembarcó en México en 1817 para combatir a favor de la insurgencia. ¿En qué año?",
        "opciones": ["A) 1815", "B) 1816", "C) 1817", "D) 1818"],
        "repuesta_correcta": "C"
    },
    {
        "pregunta": "16. ¿Qué sucedió el 16 de noviembre de 1820?",
        "opciones": ["A) Fernando VII jura la Constitución de Cádiz", "B) Agustín de Iturbide sale de la Ciudad de México para combatir a Vicente Guerrero", "C) Expedición de Francisco Javier Mina", "D) Agustín de Iturbide invita a Vicente Guerrero a una reunión"],
        "respuesta_correcta": "B"
    }
]