import os

STATIC_DIR = './static'

def get_mime_type(file_path):
    MIME_TYPES = {
        '.html': 'text/html',
        '.css': 'text/css',
        '.js': 'application/javascript',
        '.json': 'application/json',
        '.txt': 'text/plain',
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
    }
    ext = os.path.splitext(file_path)[1]
    return MIME_TYPES.get(ext, 'application/octet-stream')

def index_handler(conn, addr, body):
    index_path = os.path.join(STATIC_DIR, 'index.html')
    if os.path.isfile(index_path):
        with open(index_path, 'rb') as f:
            content = f.read()
        response = f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: {len(content)}\r\n\r\n".encode() + content
        conn.sendall(response)
    else:
        html_content = """<!DOCTYPE html><html><head><title>404</title></head><body><h1>Dosya Bulunamadı</h1></body></html>"""
        response = f"HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\nContent-Length: {len(html_content)}\r\n\r\n{html_content}"
        conn.sendall(response.encode())

def echo_handler(conn, addr, body):
    response_body = f'{{"received": {body.strip()}}}'
    response = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: {len(response_body)}\r\n\r\n{response_body}"
    conn.sendall(response.encode())

def hello_handler(conn, addr, body):
    response_body = '{"message": "Merhaba, dünya!"}'
    response = f"HTTP/1.1 200 OK\r\nContent-Type: application/json\r\nContent-Length: {len(response_body)}\r\n\r\n{response_body}"
    conn.sendall(response.encode())

def favicon_handler(conn, addr, body):
    html_content = """<!DOCTYPE html><html><head><title>404</title></head><body><h1>404 - Bulunamadı</h1></body></html>"""
    response = f"HTTP/1.1 404 Not Found\r\nContent-Type: text/html\r\nContent-Length: {len(html_content)}\r\n\r\n{html_content}"
    conn.sendall(response.encode())

def admin_handler(conn, addr, body):
    html_content = """<!DOCTYPE html>
<html>
<head><title>Admin Panel</title></head>
<body>
    <h1>Admin Paneline Hoşgeldiniz</h1>
    <p>Burada yönetim işlemleri olabilir.</p>
</body>
</html>"""
    response = f"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: {len(html_content)}\r\n\r\n{html_content}"
    conn.sendall(response.encode())
