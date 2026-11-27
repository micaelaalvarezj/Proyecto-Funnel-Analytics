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
    eventos_vistos = set()

    for evento in eventos_web:
        evento["etapa"] = evento["etapa"].strip().lower()
        clave = (evento["user id"], evento["etapa"])
        if clave not in eventos_vistos:
            eventos_vistos.add(clave)
            eventos_limpios.append(evento)

    return eventos_limpios

def contar_etapas(eventos_limpios):

    conteo_etapas = {
        "visita": 0,
        "registro": 0,
        "carrito": 0,
        "compra": 0
    }

    for evento in eventos_limpios:
        if evento["etapa"] in conteo_etapas:
            conteo_etapas[evento["etapa"]] += 1
    return conteo_etapas

eventos_limpios = limpiar_eventos_web(eventos_web)
conteo_etapas = contar_etapas(eventos_limpios)
print(conteo_etapas)
