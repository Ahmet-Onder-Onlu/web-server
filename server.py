import socket
import os
import threading
from datetime import datetime
from routes import handlers

HOST = '0.0.0.0'
PORT = 8080
STATIC_DIR = './static'

def log_request(addr, method, path):
    log_line = f"[{datetime.now().isoformat(sep=' ', timespec='seconds')}] {addr[0]} {method} {path}\n"
    with open("server.log", "a") as log_file:
        log_file.write(log_line)

def render_404():
    html = """<!DOCTYPE html>
<html>
<head>
    <title>404 - Sayfa Bulunamadı</title>
    <meta charset="UTF-8">
</head>
<body>
    <h1>404 - Sayfa Bulunamadı</h1>
    <p>Aradığınız sayfa mevcut değil.</p>
</body>
</html>"""
    return f"HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\nContent-Length: {len(html)}\r\n\r\n{html}".encode()

def render_500():
    html = """<!DOCTYPE html>
<html>
<head>
    <title>500 - Sunucu Hatası</title>
    <meta charset="UTF-8">
</head>
<body>
    <h1>500 - Dahili Sunucu Hatası</h1>
    <p>Beklenmedik bir hata oluştu.</p>
</body>
</html>"""
    return f"HTTP/1.1 500 Internal Server Error\r\nContent-Type: text/html\r\nContent-Length: {len(html)}\r\n\r\n{html}".encode()

routes = {
    "GET": {},
    "POST": {},
}

def route(method, path):
    def decorator(func):
        routes[method][path] = func
        return func
    return decorator

# Route fonksiyonlarını buraya import edip map edeceğiz
route("GET", "/")(handlers.index_handler)
route("POST", "/api/echo")(handlers.echo_handler)
route("GET", "/api/hello")(handlers.hello_handler)
route("GET", "/favicon.ico")(handlers.favicon_handler)
route("GET", "/admin")(handlers.admin_handler)

def handle_request(conn, addr):
    try:
        request = conn.recv(4096).decode('utf-8', errors='ignore')
        if not request:
            return

        headers, body = request.split("\r\n\r\n", 1) if "\r\n\r\n" in request else (request, "")
        request_line = headers.splitlines()[0]
        method, path, _ = request_line.split(" ", 2)

        log_request(addr, method, path)
        print(f"İstek: {method} {path}")

        if method == "GET" and path.startswith("/static"):
            file_path = STATIC_DIR + path[len("/static"):]
            if os.path.isfile(file_path):
                with open(file_path, 'rb') as f:
                    content = f.read()
                mime = handlers.get_mime_type(file_path)
                response = f"HTTP/1.1 200 OK\r\nContent-Type: {mime}\r\nContent-Length: {len(content)}\r\n\r\n".encode() + content
                conn.sendall(response)
            else:
                conn.sendall(render_404())
            return

        if method in routes and path in routes[method]:
            routes[method][path](conn, addr, body)
        else:
            if method not in routes:
                response = "HTTP/1.1 405 Method Not Allowed\r\n\r\n"
                conn.sendall(response.encode())
                return
            conn.sendall(render_404())

    except Exception as e:
        print(f"[HATA] {e}")
        try:
            conn.sendall(render_500())
        except:
            pass
    finally:
        conn.close()

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"Sunucu çalışıyor: http://{HOST}:{PORT}")

        try:
            while True:
                conn, addr = s.accept()
                thread = threading.Thread(target=handle_request, args=(conn, addr))
                thread.start()
        except KeyboardInterrupt:
            print("\nSunucu kapatılıyor...")

if __name__ == "__main__":
    start_server()
