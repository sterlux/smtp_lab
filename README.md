# 📧 SMTP Lab -- Python

Práctica para comprender el funcionamiento del protocolo
**SMTP** implementando un cliente de correo en Python.

El objetivo no es solo enviar correos, sino **entender el flujo del
protocolo**, los comandos intercambiados y cómo se construye un mensaje
MIME con texto, HTML y adjuntos.

---

## 🎯 Objetivos de Aprendizaje

Al finalizar esta práctica el estudiante podrá:

- Explicar el flujo básico de SMTP (`EHLO`, `MAIL FROM`, `RCPT TO`,
  `DATA`, `QUIT`)
- Enviar correos en texto plano
- Enviar correos con contenido HTML
- Enviar correos con archivos adjuntos
- Analizar el diálogo SMTP usando modo verbose
- Identificar errores comunes de conexión

---

## 🧰 Requisitos

- Python 3.10+
- Docker (recomendado para MailHog)

---

## 🚀 Setup del Entorno

### 1️⃣ Clonar el repositorio

```bash
git clone https://github.com/sterlux/smtp_lab.git
cd smtp_lab
```

---

### 2️⃣ Crear entorno virtual

```bash
python -m venv .venv
```

Activar entorno:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

No se requieren librerías externas (solo librerías estándar de Python).

---

## 🖥️ Levantar Servidor SMTP Local (MailHog)

Para evitar usar credenciales reales, usaremos **MailHog** como servidor
SMTP de pruebas.

### Ejecutar con Docker:

```bash
docker run -d --name mailhog -p 1025:1025 -p 8025:8025 mailhog/mailhog
```

- SMTP: `localhost:1025`
- Bandeja web: http://localhost:8025

---

## 📌 Uso del Programa

El archivo principal es:

    smtp_client.py

---

### ✅ Enviar correo de texto plano

```bash
python smtp_client.py --mode text --verbose
```

---

### ✅ Enviar correo con HTML

```bash
python smtp_client.py --mode html --verbose
```

---

### ✅ Enviar correo con adjunto

Crear archivo de prueba:

```bash
echo "archivo de prueba" > prueba.txt
```

Enviar:

```bash
python smtp_client.py --mode attach --attach prueba.txt --verbose
```

---

## 🔍 Parámetros Disponibles

Parámetro Descripción

---

`--host` Host SMTP (default: localhost)
`--port` Puerto SMTP (default: 1025)
`--mode` text, html, attach
`--attach` Ruta del archivo a adjuntar
`--verbose` Muestra diálogo SMTP en consola
`--starttls` Activa STARTTLS
`--user` Usuario SMTP
`--pass_env` Variable de entorno donde está el password
`--timeout` Tiempo máximo de conexión en segundos

---

## 🧪 Ejercicios Obligatorios

Cada equipo debe:

1.  Enviar un correo texto plano.
2.  Enviar un correo HTML.
3.  Enviar un correo con adjunto.
4.  Ejecutar al menos un caso de error (puerto incorrecto o host
    inválido).
5.  Analizar el diálogo SMTP mostrado en consola.

---

## 📄 Entregables

- Código funcionando
- 3 capturas de pantalla desde MailHog:
  - Texto plano
  - HTML
  - Con adjunto
- Tabla de errores documentada
- Respuestas a las preguntas de análisis

---

## 🧠 Preguntas de análisis

1️⃣ ¿Qué función cumple server.ehlo() dentro del flujo SMTP del programa?
El cliente manda el comando ehlo con su nombre y el servidor responde con el código 250 y una lista de qué capacidades soporta

2️⃣ ¿Qué diferencia práctica existe entre usar msg.set_content() y msg.add_alternative() en la construcción del mensaje?
El msg.set_content() sirve para el contenido principal del texto, msg.add_alternative() es una forma alternativa de este normalmente HTML

3️⃣ ¿Qué sucede internamente cuando se ejecuta server.send_message(msg)?
Convierte el objeto de python en un SMTP y ejecuta los comandos necesarios para enviar un email

4️⃣ ¿Por qué el método starttls() necesita un contexto creado con ssl.create_default_context()?
Que versiones de TLS están permitidas, certificados en que confiar, configuraciones de seguridad, etc..

5️⃣ ¿Qué tipo de información imprime server.set_debuglevel(1) durante la ejecución?
Imprime todo el diálogo entre el cliente y el servidor, incluyendo comandos por parte del cliente, respuestas del server y en general, el flujo completo del envío de correo, sirviendo de ayuda al momento de identificar problemas en el sistema, ya sean de conexión, autenticación o envío.

6️⃣ ¿Cómo se codifica el archivo adjunto cuando se agrega con msg.add_attachment()?
Se lee como bytes, se adjunta como maintype="application", subtype="octet-stream" y python lo codifica en base 64.

7️⃣ ¿Qué ventaja tiene usar la estructura with smtplib.SMTP(...) as server: en lugar de abrir y cerrar la conexión manualmente?
Permite una conexión más segura. El with vaa permitir que la conexión se cierre de forma automática al finalizar el bloque de código, aun cuando ocurra una excepción en la ejecución. Con esto se evita la fuga de recursos, conexiones abiertas y el programa es más robusto.

8️⃣ ¿Qué impacto tiene el parámetro timeout al crear la conexión SMTP?
Establece el tiempo, en este caso en segundos que debe esperar el programa para tener una respuesta del servidor antes de que termine y lance una excepción. Cuando no se tiene un timeout el programa se puede quedar esperando hasta el infinito, sin ninguna respuesta. Contrario a cuando tiene un timeout que ayuda a que falle rápido y se pueda manejar mejor los errores.

9️⃣ ¿Qué función cumple el método server.login() y en qué escenarios es necesario?
Envía las credenciales, en este caso usuario y contraseña, cifradas al servidor para autenticarte. Es necesario cuando se enfrentan a escenarios de retransmisión, como lo pueden ser los servicios modernos de correo electrónico, lo cual piden esos parámetros para asegurarse que nadie utilice sus servidores como plataforma para spam.

🔟 ¿Por qué el programa obtiene la contraseña desde una variable de entorno en lugar de definirla directamente en el código?
Para no mostrar datos sensibles y dar acceso a todos aquellos que lleguen a mirar el repositorio en github. Se reduce el riesgo de filtrado de información y permite cumplir con estándares de seguridad. Además ayuda a tener una mayor capacidad de flexibilidad al solo estar cambiando el entorno y no el código fuente.


---

## 🛡️ Seguridad

El password SMTP no debe colocarse directamente en el código.\
Debe utilizarse una variable de entorno:

```bash
export SMTP_PASS="mi_password"
```

Y ejecutar:

```bash
python smtp_client.py --host smtp.servidor.com --port 587 --starttls --user usuario --pass_env SMTP_PASS
```

---

## 📚 Modelo OSI

Este laboratorio trabaja principalmente en:

- Capa 7 -- Aplicación (SMTP)
- Capa 4 -- Transporte (TCP)
- Capa 3 -- Red (IP)

---

## 📌 Nota Final

SMTP no garantiza entrega en bandeja de entrada.\
Solo garantiza que el servidor receptor aceptó el mensaje.

Comprender esta diferencia es clave en redes.
