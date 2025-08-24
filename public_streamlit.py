import time
import socket
import subprocess
from pyngrok import ngrok

STREAMLIT_CMD = ["streamlit", "run", "Home.py", "--server.headless=true", "--server.port=8501"]

def wait_for_port(host="127.0.0.1", port=8501, timeout=30):
    t0 = time.time()
    while time.time() - t0 < timeout:
        with socket.socket() as s:
            s.settimeout(1)
            try:
                s.connect((host, port))
                return True
            except OSError:
                time.sleep(0.3)
    return False

if __name__ == "__main__":
    # 1) start streamlit
    proc = subprocess.Popen(STREAMLIT_CMD)

    try:
        # 2) wait for the server
        if not wait_for_port():
            raise RuntimeError("Streamlit didn't start on port 8501 in time.")

        # 3) open a public URL
        tunnel = ngrok.connect(8501, "http")
        print("\nPublic URL:", tunnel.public_url)
        print("(Keep this script running while people are using the app.)\n")

        # 4) block
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        pass
    finally:
        try:
            ngrok.kill()
        except Exception:
            pass
        proc.terminate()
