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

def detectar_fugas(conteo_etapas):

    usuarios_visita = conteo_etapas["visita"]
    usuarios_registro = conteo_etapas["registro"]
    usuarios_carrito = conteo_etapas["carrito"]
    usuarios_compra = conteo_etapas["compra"]

    conversion_visita_registro = round((usuarios_registro / usuarios_visita) * 100, 1)
    conversion_registro_carrito = round((usuarios_carrito / usuarios_registro) * 100, 1)
    conversion_carrito_compra = round((usuarios_compra / usuarios_carrito) * 100, 1)

    caida_visita_registro = 100 - conversion_visita_registro
    caida_registro_carrito = 100 - conversion_registro_carrito
    caida_carrito_compra = 100 - conversion_carrito_compra

    caidas = [caida_visita_registro, caida_registro_carrito, caida_carrito_compra]
    mayor_caida = max(caidas)

    if mayor_caida == caida_visita_registro:
        fuga = "Visita a Registro"
    elif mayor_caida == caida_registro_carrito:
        fuga = "Registro a Carrito"
    else:
        fuga = "Carrito a Compra"
    
    return conversion_visita_registro, conversion_registro_carrito, conversion_carrito_compra, caida_visita_registro, caida_registro_carrito, caida_carrito_compra, mayor_caida, fuga


eventos_limpios = limpiar_eventos_web(eventos_web)
conteo_etapas = contar_etapas(eventos_limpios)
(conversion_visita_registro,
 conversion_registro_carrito,
 conversion_carrito_compra,
 caida_visita_registro,
 caida_registro_carrito,
 caida_carrito_compra,
 mayor_caida,
 fuga) = detectar_fugas(conteo_etapas)

print("USUARIOS POR ETAPA")
print(f"Visitas:{conteo_etapas['visita']}")
print(f"Registros:{conteo_etapas['registro']}")
print(f"Carritos:{conteo_etapas['carrito']}")
print(f"Compras:{conteo_etapas['compra']}")

print("TASAS DE CONVERSIÓN")
print(f"Visita-Registro: {conversion_visita_registro:.1f}%")
print(f"Registro-Carrito: {conversion_registro_carrito:.1f}%")
print(f"Carrito-Compra: {conversion_carrito_compra:.1f}%")

print("CAÍDAS DE CONVERSIÓN")
print(f"Visita-Registro: {caida_visita_registro:.1f}%")
print(f"Registro-Carrito: {caida_registro_carrito:.1f}%")
print(f"Carrito-Compra: {caida_carrito_compra:.1f}%")

print("MAYOR FUGA DETECTADA")
print(f"Etapa: {fuga}")
print(f"Caída: {mayor_caida:.1f}%")