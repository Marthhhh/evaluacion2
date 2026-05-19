# Auditoría Perimetral de Puertos Expuestos (Shodan)

## 1. Definición del Contexto y Narrativa
* **Stakeholder:** Ingeniero de Seguridad Perimetral / Administrador de Redes.
* **Propuesta de Valor (Problema/Solución):** Las empresas suelen dejar puertos de administración abiertos accidentalmente hacia internet, creando brechas críticas. Esta aplicación resuelve este problema al consultar automáticamente el motor de Shodan para detectar si una dirección IP pública tiene puertos críticos expuestos (como SSH o Telnet). Esto permite al administrador visualizar la vulnerabilidad y cerrar los puertos en el firewall perimetral antes de sufrir un ataque.

## 2. Guía de Configuración
Para que el script funcione correctamente y de forma segura, no se utilizan contraseñas en el código. Se requiere configurar la siguiente variable de entorno en el sistema anfitrión:
* `SHODAN_API_KEY`: Contiene el token de autenticación de la API de Shodan.

## 3. Instrucciones de Ejecución
La aplicación está contenerizada para asegurar su portabilidad. Para construir y ejecutar la imagen, se utiliza un script de automatización (`build.sh`) que ejecuta internamente los siguientes comandos de Docker:

* Comando para construir la imagen:
`docker build -t app-seguridad-redes .`

* Comando para ejecutar el contenedor inyectando la variable de entorno:
`docker run --name samplerunning -e SHODAN_API_KEY=$SHODAN_API_KEY app-seguridad-redes`