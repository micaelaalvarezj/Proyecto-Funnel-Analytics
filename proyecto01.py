eventos_web = [
{"user id": "U01", "etapa": "visita", "dispositivo": "mobile"},
{"user id": "U01", "etapa": "visita", "dispositivo": "mobile"},
{"user id": "U01", "etapa": "registro", "dispositivo": "mobile"},
{"user id": "U01", "etapa": "carrito", "dispositivo": "mobile"},
{"user id": "U01", "etapa": "compra", "dispositivo": "mobile"},
{"user id": "U02", "etapa": "Visita", "dispositivo": "desktop"},
{"user id": "U02", "etapa": "registro", "dispositivo": "desktop"},
{"user id": "U02", "etapa": "carrito", "dispositivo": "desktop"},
{"user id": "U03", "etapa": "visita", "dispositivo": "mobile"},
{"user id": "U03", "etapa": "registro", "dispositivo": "mobile"},
{"user id": "U04", "etapa": "visita", "dispositivo": "desktop"},
{"user id": "U05", "etapa": "visita", "dispositivo": "mobile"},
{"user id": "U05", "etapa": "registro", "dispositivo": "mobile"},
{"user id": "U05", "etapa": "carrito", "dispositivo": "mobile"},
{"user id": "U05", "etapa": "compra", "dispositivo": "mobile"},
{"user id": "U06", "etapa": "visita", "dispositivo": "tablet"}
]

def limpiar_eventos_web(eventos_web):
    eventos_limpios = []

    for evento in eventos_web:
        evento["etapa"] = evento["etapa"].strip().lower()
        eventos_limpios.append(evento)
    return eventos_limpios

eventos_limpios = limpiar_eventos_web(eventos_web)
print(eventos_limpios)

