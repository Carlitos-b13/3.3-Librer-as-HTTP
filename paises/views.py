
import requests
from django.shortcuts import render

def buscar_pais(request):
    data = None
    status_code = None
    mensaje = ""

    if request.method == "POST":
        pais = request.POST.get("pais")

        try:
            url = f"https://restcountries.com/v3.1/name/{pais}"
            respuesta = requests.get(url)
            status_code = respuesta.status_code

            if status_code == 200:
                data = respuesta.json()[0]
                mensaje = "Consulta exitosa"
            elif status_code == 404:
                mensaje = "País no encontrado"
            elif status_code == 500:
                mensaje = "Error en el servidor"
            elif status_code == 401 or status_code == 403:
                mensaje = "Acceso no autorizado"
            else:
                mensaje = "Error desconocido"

        except requests.exceptions.RequestException:
            mensaje = "Error al conectar con la API"

    return render(request, "paises.html", {
        "data": data,
        "status_code": status_code,
        "mensaje": mensaje
    })