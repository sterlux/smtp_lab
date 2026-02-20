import argparse
import os
import smtplib
import ssl
from email.message import EmailMessage
from pathlib import Path


def build_message(sender: str, recipient: str, subject: str, body_text: str, body_html: str | None = None) -> EmailMessage:
    msg = EmailMessage()
    msg["From"] = sender
    msg["To"] = recipient
    msg["Subject"] = subject

    # Texto plano (siempre)
    msg.set_content(body_text)

    # HTML (opcional)
    if body_html:
        msg.add_alternative(body_html, subtype="html")

    return msg


def add_attachment(msg: EmailMessage, file_path: str) -> None:
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        raise FileNotFoundError(f"Attachment not found: {file_path}")

    # Detectar tipo simple (por extensión). Para práctica basta así.
    # Si quieres, puedes usar mimetypes.guess_type.
    filename = p.name
    data = p.read_bytes()

    # application/octet-stream para adjunto genérico
    msg.add_attachment(data, maintype="application", subtype="octet-stream", filename=filename)


def send_smtp(
    host: str,
    port: int,
    msg: EmailMessage,
    verbose: bool = False,
    use_starttls: bool = False,
    username: str | None = None,
    password: str | None = None,
    timeout_seconds: int = 10,
) -> None:
    """
    Envío SMTP clásico:
    - Para MailHog: host=localhost port=1025, sin TLS ni AUTH.
    - Para servidores reales: suele ser port 587 con STARTTLS y login (depende del proveedor).
    """

    context = ssl.create_default_context()

    # smtplib permite debuglevel para imprimir el diálogo SMTP (comandos y respuestas)
    debug_level = 1 if verbose else 0

    with smtplib.SMTP(host=host, port=port, timeout=timeout_seconds) as server:
        server.set_debuglevel(debug_level)

        # Identificación del cliente (EHLO) + capacidades
        server.ehlo()

        if use_starttls:
            # Upgrade a TLS (STARTTLS)
            server.starttls(context=context)
            server.ehlo()  # re-EHLO tras TLS

        if username and password:
            server.login(username, password)

        server.send_message(msg)


def main():
    parser = argparse.ArgumentParser(description="SMTP Lab client (Python)")
    parser.add_argument("--host", default="localhost")
    parser.add_argument("--port", type=int, default=1025)

    parser.add_argument("--from_addr", default="sender@example.com")
    parser.add_argument("--to_addr", default="student@example.com")
    parser.add_argument("--subject", default="SMTP Lab Test")

    parser.add_argument("--mode", choices=["text", "html", "attach"], default="text")
    parser.add_argument("--attach", default=None, help="Path to attachment for attach mode")
    parser.add_argument("--verbose", action="store_true", help="Print SMTP dialogue (debug)")
    parser.add_argument("--starttls", action="store_true", help="Use STARTTLS (for real SMTP servers)")
    parser.add_argument("--user", default=None, help="SMTP username (optional)")
    parser.add_argument("--pass_env", default=None, help="Env var name holding SMTP password (optional)")
    parser.add_argument("--timeout", type=int, default=10)

    args = parser.parse_args()

    body_text = (
        "Hola!\n\n"
        "Este correo fue enviado desde un cliente SMTP en Python.\n"
        "Si estás viendo esto en MailHog, tu envío funcionó.\n\n"
        "Saludos,\nSMTP Lab\n"
    )

    body_html = (
        "<h1>Hola!</h1>"
        "<p>Este correo fue enviado desde un <b>cliente SMTP</b> en Python.</p>"
        "<ul>"
        "<li>Texto plano</li>"
        "<li>HTML</li>"
        "<li>Adjuntos</li>"
        "</ul>"
        "<p>— SMTP Lab</p>"
    )

    # Construir mensaje según modo
    if args.mode == "text":
        msg = build_message(args.from_addr, args.to_addr, args.subject, body_text)
    elif args.mode == "html":
        msg = build_message(args.from_addr, args.to_addr, args.subject, body_text, body_html=body_html)
    else:
        msg = build_message(args.from_addr, args.to_addr, args.subject, body_text, body_html=body_html)
        if not args.attach:
            raise SystemExit("attach mode requires --attach /path/to/file")
        add_attachment(msg, args.attach)

    print(msg)

    password = os.environ.get(args.pass_env) if args.pass_env else None

    send_smtp(
        host=args.host,
        port=args.port,
        msg=msg,
        verbose=args.verbose,
        use_starttls=args.starttls,
        username=args.user,
        password=password,
        timeout_seconds=args.timeout,
    )

    print("\n✅ Sent! Check MailHog inbox at http://localhost:8025\n")


if __name__ == "__main__":
    main()
