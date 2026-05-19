import os
import requests
import sys

def consultar_shodan(ip):
    # SEGURIDAD: Leer token desde el sistema (NO hardcodeado) según requerimiento
    api_key = os.getenv('SHODAN_API_KEY')
    
    if not api_key:
        print("ERROR CRÍTICO: La variable 'SHODAN_API_KEY' no está configurada.")
        sys.exit(1)

    url = f"https://api.shodan.io/shodan/host/{ip}?key={api_key}"
    print(f"--- Consultando IP: {ip} en Shodan ---")

    try:
        response = requests.get(url, timeout=10)

        # MANEJO DE ERRORES HTTP (>= 4 tipos requeridos)
        if response.status_code == 401:
            print("Error 401: Clave de API de Shodan inválida.")
            sys.exit(1)
        elif response.status_code == 404:
            print(f"Error 404: La IP {ip} no tiene registros públicos en Shodan.")
            sys.exit(1)
        elif response.status_code != 200:
            print(f"Error HTTP no esperado: {response.status_code}")
            sys.exit(1)

        datos = response.json()
        
        # EXTRACCIÓN DE DATOS (>= 3 campos procesados)
        organizacion = datos.get('org', 'Desconocida')
        isp = datos.get('isp', 'Desconocido')
        puertos = datos.get('ports', [])

        print("\n[+] RESULTADOS:")
        print(f"    - Organización: {organizacion}")
        print(f"    - Proveedor (ISP): {isp}")
        print(f"    - Puertos Expuestos: {puertos if puertos else 'Ninguno'}")

    except requests.exceptions.Timeout:
        print("Error de Red: Timeout con la API de Shodan.")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print("Error de Red: Fallo de conexión o DNS.")
        sys.exit(1)

if __name__ == "__main__":
    consultar_shodan("8.8.8.8")