from flask import Flask, render_template
import psutil, socket, platform

app = Flask(__name__)

# Example info, replace with actual data or config
NAME = "PRAMOD WAGH"
ADDRESS = "Bangalore, India"

@app.route("/")
def index():
    system_info = {
        "name": NAME,
        "address": ADDRESS,
        "hostname": socket.gethostname(),
        "os": platform.system(),
        "os_version": platform.version(),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "ram_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage('/').percent,
    }
    return render_template("dashboard.html", info=system_info)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
