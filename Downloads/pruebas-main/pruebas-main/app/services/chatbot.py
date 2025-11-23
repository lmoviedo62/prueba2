# app/services/chatbot.py
from typing import Literal
import random

EmotionType = Literal["muy_mal", "triste", "neutral", "bien", "muy_bien"]

last_shown_versions = {}

def detect_crisis(text: str) -> bool:
    crisis_keywords = [
        "suicidio", "suicidarme", "matarme", "morir", "muerte", 
        "hacerme daño", "cortarme", "no quiero vivir", "acabar con todo"
    ]
    return any(keyword in text.lower() for keyword in crisis_keywords)

def get_crisis_response() -> str:
    return """🆘 NECESITAS AYUDA INMEDIATA

📞 Línea 106 (24/7, gratuita)
📞 Línea 123 (Emergencias)
📧 bienestar@ucatolica.edu.co

Tu vida es valiosa. No estás solo/a.
Llama AHORA. 💜"""

def get_next_version(option_id: str, total: int = 3) -> int:
    if option_id not in last_shown_versions:
        version = random.randint(0, total - 1)
    else:
        version = (last_shown_versions[option_id] + 1) % total
    last_shown_versions[option_id] = version
    return version

OPCIONES_CONTENIDO = {
    # ===== MUY MAL =====
    "muy_mal_respiracion": [
        "🫁 RESPIRACIÓN 4-7-8\n\n1. Inhala: 1-2-3-4\n2. Sostén: 1-2-3-4-5-6-7\n3. Exhala: 1-2-3-4-5-6-7-8\n\nRepite 4 veces. Activa tu sistema nervioso parasimpático.",
        "🫁 RESPIRACIÓN CUADRADA\n\nInhala 4 seg → Sostén 4 → Exhala 4 → Sostén 4\n\nRepite 5 ciclos. Reduce cortisol inmediatamente.",
        "🫁 RESPIRACIÓN 5-5\n\nInhala 5 segundos\nExhala 5 segundos\n\nCuenta en voz alta. Esto interrumpe el circuito de pánico."
    ],
    
    "muy_mal_consejo": [
        "💭 REALIDAD:\n• Este momento es temporal\n• Has sobrevivido el 100% de tus peores días\n• Los pensamientos no son hechos\n\nContacta: Línea 106 o bienestar@ucatolica.edu.co",
        "💭 VERDAD:\n• Tu dolor es real y válido\n• Mereces compasión\n• Pedir ayuda es fortaleza\n\n¿Puedes estar seguro/a las próximas 24h? Solo eso.",
        "💭 AHORA:\n• No necesitas ver el futuro\n• Solo da el siguiente paso\n• ¿Estás seguro/a? → contacta a 1 persona\n\nLínea 106 disponible 24/7."
    ],
    
    "muy_mal_grounding": [
        "⚓ TÉCNICA 5-4-3-2-1\n\nNombra en VOZ ALTA:\n5 cosas que VES\n4 que TOCAS\n3 que OYES\n2 que HUELES\n1 que SABOREAS\n\nTe ancla al presente.",
        "⚓ GROUNDING FÍSICO\n\n1. Presiona pies en el suelo (30 seg)\n2. Toca algo frío\n3. Aprieta puños 10 veces\n\nTu cuerpo te trae al ahora.",
        "⚓ AGUA FRÍA\n\nLava manos/cara con agua fría:\n• Siente temperatura\n• Escucha el sonido\n• Cuenta 60 segundos\n\nActiva nervio vago, calma respuesta."
    ],
    
    "muy_mal_recursos": [
        "🆘 CONTACTOS:\n📞 106 - Línea de vida (24/7)\n📞 123 - Emergencias\n📧 bienestar@ucatolica.edu.co\n\nDi: 'Necesito ayuda urgente'\nNo estés solo/a.",
        "🆘 PLAN:\n1. ¿Peligro ahora? → 123\n2. ¿Pensamientos suicidas? → 106\n3. ¿Crisis fuerte? → Bienestar\n\nRegla: No estar solo/a próximas horas.",
        "🆘 OPCIONES:\n• Llama a amigo/familiar YA\n• Ve a lugar público (no estés solo)\n• Apps: Calm Harm, MindShift\n\nLínea 106 siempre disponible."
    ],
    
    # ===== TRISTE =====
    "triste_meditacion": [
        "🧘 ACEPTACIÓN\n\n1. Cierra ojos, respira 2 min\n2. Nota DÓNDE sientes tristeza\n3. Respira hacia esa zona\n4. Repite: 'Puedo sentir esto'\n\nNo combatas, observa.",
        "🧘 HOJAS EN RÍO\n\nCierra ojos. Imagina río.\nCada pensamiento = hoja flotando.\n\nNo detengas hojas.\nSolo OBSERVA pasar.\n\nTú estás en la orilla, seguro.",
        "🧘 COLOR\n\nInhala: Luz dorada (5 seg)\nExhala: Gris sale (7 seg)\n\n10 respiraciones.\nVisualización cambia química cerebral."
    ],
    
    "triste_consejo": [
        "💬 PERMISO:\n✓ Llorar (libera cortisol)\n✓ Pedir ayuda\n✓ Tomarte tiempo\n✓ No 'estar bien' hoy\n\n¿Qué necesita tu cuerpo AHORA?",
        "💬 TU TRISTEZA:\n• No es debilidad\n• Indica algo importante\n• Es temporal\n• Merece validación\n\nPregunta: ¿Qué necesito hoy?",
        "💬 METÁFORA:\nTristeza = mochila pesada.\n\nPuedes:\n• Reconocer que pesa\n• Pedir ayuda para llevarla\n• Avanzar a tu ritmo\n\n¿Qué llevas que no es tuyo?"
    ],
    
    "triste_activacion": [
        "⚡ MICRO-PASOS\n\n1. Levántate 5 min\n2. Lava cara\n3. Bebe agua\n4. Abre ventana\n\nAcción precede motivación.\nNo al revés.",
        "⚡ RESCATE:\n□ Ducha 10 min\n□ Ropa limpia\n□ Come algo\n□ 5 min de sol\n\nNo necesitas sentirte bien.\nSolo moverte un poco.",
        "⚡ CONEXIÓN:\n• Mensaje a 1 persona\n• Llamada 2 minutos\n• Salir a tienda\n\nAislamiento alimenta tristeza.\nConexión la reduce."
    ],
    
    "triste_recursos": [
        "📚 TRISTEZA:\n• Respuesta normal a pérdida\n• Tiene función: procesar\n• Es temporal\n• No significa que estés 'mal'\n\nBienestar: bienestar@ucatolica.edu.co",
        "📚 TRISTEZA vs DEPRESIÓN:\n\nTRISTEZA: ligada a evento, variable\nDEPRESIÓN: persistente >2 semanas\n\nSi es lo 2do → busca ayuda profesional.",
        "📚 QUÉ AYUDA:\n✓ Hablar sin juicio\n✓ Llorar\n✓ Movimiento suave\n✓ Luz solar\n✓ Auto-compasión\n\n¿Cuál intentas hoy?"
    ],
    
    # ===== NEUTRAL =====
    "neutral_reflexion": [
        "🤔 CHEQUEO:\n1. ¿Evito sentir algo?\n2. ¿Neutral o agotado?\n3. ¿Qué necesito hoy?\n\nA veces 'neutral' = fatiga emocional.",
        "🤔 INVENTARIO:\n• ¿Qué me dio energía esta semana?\n• ¿Qué me la quitó?\n• ¿Qué quiero más/menos?\n\nConciencia = primer paso.",
        "🤔 GRATITUD:\n3 cosas que funcionaron hoy:\n1. ___\n2. ___\n3. ___\n\nEntrena cerebro a notar lo bueno."
    ],
    
    "neutral_autocuidado": [
        "💚 BÁSICO:\n□ ¿Comiste?\n□ ¿Agua?\n□ ¿Dormiste suficiente?\n□ ¿Algo que disfrutas?\n\nLo básico es fundamental.",
        "💚 RUTINA:\nMAÑANA: Estiramiento + desayuno\nNOCHE: Sin pantallas 30min + respiración\n\nConsistencia > intensidad.",
        "💚 PREVENCIÓN:\nInvierte ahora en:\n• Contacto social\n• Ejercicio\n• Hobbies\n• Aire libre\n\nTu yo futuro lo agradecerá."
    ],
    
    "neutral_proposito": [
        "🎯 DIRECCIÓN:\n¿Qué te importa realmente?\n¿Qué pequeño paso dar?\n\nNo necesitas plan maestro.\nSolo siguiente acción.",
        "🎯 VALORES:\n□ Familia\n□ Aprendizaje\n□ Creatividad\n□ Salud\n□ Conexión\n\n¿Tus acciones reflejan tus valores?",
        "🎯 MICRO-METAS:\n1 cosa NUEVA probar: ___\n1 VIEJA retomar: ___\n1 persona contactar: ___\n\nPequeño = sostenible."
    ],
    
    "neutral_conexion": [
        "🤝 CULTIVAR:\n• Llama amigo que no ves\n• Almuerza con compañero\n• Mensaje a familiar\n\nConexiones se cuidan en calma.",
        "🤝 CALIDAD:\n¿Quién te hace sentir:\n• Escuchado\n• Aceptado\n• Apoyado?\n\nInvierte tiempo ahí.",
        "🤝 DAR:\n• Pregunta cómo está alguien\n• Ofrece ayuda\n• Solo escucha\n\nDar también nutre."
    ],
    
    # ===== BIEN =====
    "bien_mantener": [
        "😊 PROTEGER:\n□ ¿Qué funcionó?\n□ Repite patrones\n□ Evita sobrecarga\n□ Anticipa desafíos\n\nBienestar se cuida activamente.",
        "😊 FACTORES:\n¿Qué contribuyó?\n• ¿Mejor sueño?\n• ¿Conexión?\n• ¿Ejercicio?\n\nREPLICA lo que funciona.",
        "😊 BANCO EMOCIONAL:\nGuarda:\n• Fotos alegres\n• Mensajes significativos\n• Logros\n\nUsa en días difíciles."
    ],
    
    "bien_crecimiento": [
        "🌱 APROVECHAR:\n• Aprende algo nuevo\n• Sal de zona confort\n• Inicia proyecto\n\nCrece cuando tienes energía.",
        "🌱 DESAFÍO:\n• Habla con alguien nuevo\n• Prueba actividad diferente\n• Lee tema desconocido\n\nCrecer = ligera incomodidad.",
        "🌱 META SMART:\nEspecífica + Medible + Alcanzable\n\nEj: 'Leer 10 pág diarias'\n\n¿Cuál es la tuya?"
    ],
    
    "bien_contribuir": [
        "💝 DAR:\n• Tiempo (voluntariado)\n• Escucha activa\n• Conocimiento\n• Amabilidad aleatoria\n\nDar nutre al dador.",
        "💝 IMPACTO:\n• Sonríe a desconocidos\n• Ayuda sin pedir\n• Reconoce esfuerzo ajeno\n\nPequeñas acciones = gran efecto.",
        "💝 AGRADECER:\nA quien te ayudó:\n• Mensaje sincero\n• Llamada\n• Reconocimiento\n\nGratitud = vínculo."
    ],
    
    "bien_disfrutar": [
        "🎉 CELEBRAR:\n• Reconoce tu esfuerzo\n• Date un gusto\n• Comparte con alguien\n\nNo minimices victorias.",
        "🎉 CONSCIENTE:\nHaz algo que DISFRUTES:\n• Sin culpa\n• Sin prisa\n• Atención plena\n\nPlacer = salud.",
        "🎉 SIMPLE:\n• Café tranquilo\n• Música que amas\n• Conversación profunda\n\nFelicidad en lo cotidiano."
    ],
    
    # ===== MUY BIEN =====
    "muy_bien_agradecer": [
        "🌟 GRATITUD:\n3 cosas hoy:\n1. ___\n2. ___\n3. ___\n\nSaborea este momento.\nNadie puede quitártelo.",
        "🌟 SAVORING:\n1. Nota: 'Me siento muy bien'\n2. Pausa 30 seg\n3. ¿Dónde lo sientes?\n4. Guarda memoria\n\nEntrena cerebro a lo positivo.",
        "🌟 COMPARTIR:\nTu alegría puede inspirar:\n• Comparte qué funcionó\n• Anima a quien lucha\n\nEsperanza se contagia."
    ],
    
    "muy_bien_expandir": [
        "🚀 AMPLIFICAR:\nQué te hizo sentir así:\n1. Replícalo\n2. Intensifícalo\n3. Prolóngalo\n\nMás de lo que funciona.",
        "🚀 MOMENTUM:\nAprovecha energía:\n□ Proyecto → EMPIEZA\n□ Conversación → TENLA\n□ Cambio → HAZLO\n\nEnergía atrae energía.",
        "🚀 VISUALIZA:\nTu mejor versión en 6 meses.\n\n¿Qué hace diferente?\n¿Qué hábitos tiene?\n\nEse futuro empieza hoy."
    ],
    
    "muy_bien_inspirar": [
        "✨ INSPIRA:\n• Comparte tu historia\n• Ayuda quien lo necesita\n• Muestra que es posible\n\nAlguien necesita verte brillar.",
        "✨ LIDERA:\n• Inicia conversaciones profundas\n• Propón actividades\n• Motiva alrededor\n\nLíder = quien actúa.",
        "✨ EFECTO:\nTu bienestar afecta:\n• Familia (más paciencia)\n• Amigos (más presencia)\n• Estudios (más enfoque)\n\nUn cambio en ti = muchos."
    ],
    
    "muy_bien_proteger": [
        "🛡️ PROTEGER:\n• Límites saludables\n• Descanso preventivo\n• Relaciones nutritivas\n\nProtege tu paz.",
        "🛡️ DECIR NO:\nEstar bien ≠ decir sí a todo\n\nProtege tu energía.\nGuarda para lo importante.",
        "🛡️ SOSTENIBLE:\n□ Rutinas consistentes\n□ Balance vida-estudio\n□ Tiempo para ti\n\nMaratón, no sprint."
    ],
}

def get_option_content(option_id: str) -> str:
    if option_id not in OPCIONES_CONTENIDO:
        return "Contenido no encontrado."
    versions = OPCIONES_CONTENIDO[option_id]
    version_index = get_next_version(option_id, len(versions))
    return versions[version_index]

def get_emotion_options(emotion: EmotionType) -> dict:
    responses = {
        "muy_mal": {
            "mensaje": "💜 Lamento que te sientas así. No estás solo/a.\n\n⚠️ SI PENSASTE EN HACERTE DAÑO:\n• Línea 106 (24/7)\n• bienestar@ucatolica.edu.co\n• 123\n\n¿Cómo te apoyo?",
            "opciones": [
                {"id": "muy_mal_respiracion", "label": "🫁 Respiración urgente"},
                {"id": "muy_mal_consejo", "label": "💭 Mensaje de esperanza"},
                {"id": "muy_mal_grounding", "label": "⚓ Volver al presente"},
                {"id": "muy_mal_recursos", "label": "🆘 Contactos de ayuda"}
            ]
        },
        "triste": {
            "mensaje": "💙 Tu tristeza es válida. Estoy aquí para escucharte sin juzgarte.\n\n¿Qué necesitas ahora?",
            "opciones": [
                {"id": "triste_meditacion", "label": "🧘 Meditación"},
                {"id": "triste_consejo", "label": "💬 Apoyo emocional"},
                {"id": "triste_activacion", "label": "⚡ Activarme"},
                {"id": "triste_recursos", "label": "📚 Entender tristeza"}
            ]
        },
        "neutral": {
            "mensaje": "🌿 Estar neutral está bien. Buen momento para cuidarte y reflexionar.\n\n¿En qué te enfocas?",
            "opciones": [
                {"id": "neutral_reflexion", "label": "🤔 Reflexionar"},
                {"id": "neutral_autocuidado", "label": "💚 Autocuidado"},
                {"id": "neutral_proposito", "label": "🎯 Encontrar dirección"},
                {"id": "neutral_conexion", "label": "🤝 Conectar"}
            ]
        },
        "bien": {
            "mensaje": "😊 ¡Me alegra que estés bien! Aprovecha este momento.\n\n¿Qué te gustaría explorar?",
            "opciones": [
                {"id": "bien_mantener", "label": "😊 Mantener equilibrio"},
                {"id": "bien_crecimiento", "label": "🌱 Crecer"},
                {"id": "bien_contribuir", "label": "💝 Contribuir"},
                {"id": "bien_disfrutar", "label": "🎉 Disfrutar"}
            ]
        },
        "muy_bien": {
            "mensaje": "🌟 ¡Qué maravilloso! Celebra este momento.\n\n¿Conversamos sobre?",
            "opciones": [
                {"id": "muy_bien_agradecer", "label": "🌟 Gratitud"},
                {"id": "muy_bien_expandir", "label": "🚀 Expandir"},
                {"id": "muy_bien_inspirar", "label": "✨ Inspirar"},
                {"id": "muy_bien_proteger", "label": "🛡️ Proteger"}
            ]
        }
    }
    return responses.get(emotion, {"mensaje": "Emoción no reconocida.", "opciones": []})

def respond_free_text(text: str) -> str:
    if detect_crisis(text):
        return get_crisis_response()
    
    return """Gracias por confiar en mí. Te escucho sin juzgarte.

Respira. ¿Qué necesitas ahora?

RECURSOS:
📧 bienestar@ucatolica.edu.co
📞 Línea 106 (24/7)

Pedir ayuda es fortaleza. 💜"""