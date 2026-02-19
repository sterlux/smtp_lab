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

- 1️⃣ ¿Qué función cumple server.ehlo() dentro del flujo SMTP del programa?

- 2️⃣ ¿Qué diferencia práctica existe entre usar msg.set_content() y msg.add_alternative() en la construcción del mensaje?

- 3️⃣ ¿Qué sucede internamente cuando se ejecuta server.send_message(msg)?

- 4️⃣ ¿Por qué el método starttls() necesita un contexto creado con ssl.create_default_context()?

- 5️⃣ ¿Qué tipo de información imprime server.set_debuglevel(1) durante la ejecución?

- 6️⃣ ¿Cómo se codifica el archivo adjunto cuando se agrega con msg.add_attachment()?

- 7️⃣ ¿Qué ventaja tiene usar la estructura with smtplib.SMTP(...) as server: en lugar de abrir y cerrar la conexión manualmente?

- 8️⃣ ¿Qué impacto tiene el parámetro timeout al crear la conexión SMTP?

- 9️⃣ ¿Qué función cumple el método server.login() y en qué escenarios es necesario?

- 🔟 ¿Por qué el programa obtiene la contraseña desde una variable de entorno en lugar de definirla directamente en el código?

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
