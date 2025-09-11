from flask import Flask, jsonify, request, render_template_string
import os

app = Flask(__name__)

def get_port():
    return 5002

INDEX_HTML = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Hillel Flask App</title>
    <style>
      body { font-family: system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif; margin: 2rem; }
      .card { max-width: 700px; margin: 0 auto; padding: 1.5rem; border: 1px solid #e5e7eb; border-radius: 8px; }
      input[type="text"] { width: 100%; padding: .6rem .75rem; border: 1px solid #d1d5db; border-radius: 6px; }
      button { padding: .6rem 1rem; border: 0; border-radius: 6px; background: #2563eb; color: white; cursor: pointer; }
      button:hover { background: #1e40af; }
      .row { display: flex; gap: .5rem; align-items: center; }
      .muted { color: #6b7280; }
      pre { background: #0b1020; color: #e5e7eb; padding: .75rem; border-radius: 6px; overflow-x: auto; }
    </style>
  </head>
  <body>
    <div class="card">
      <h1>Hillel Flask App</h1>
      <p class="muted">This is a minimal Flask application with a homepage and a tiny JSON API.</p>

      <h2>Greet</h2>
      <form method="POST" action="/">
        <div class="row">
          <input type="text" name="name" placeholder="Your name" value="{{ name or '' }}" />
          <button type="submit">Say hi</button>
        </div>
      </form>

      {% if greeting %}
      <p><strong>{{ greeting }}</strong></p>
      {% endif %}

      <h2>API</h2>
      <p>Health check:</p>
      <pre id="health">Fetching /api/health ...</pre>

      <p>Echo JSON:</p>
      <pre id="echo">Try POSTing JSON to /api/echo with fetch or curl.</pre>

      <script>
        // Fetch health
        fetch("/api/health")
          .then(r => r.json())
          .then(j => { document.getElementById("health").textContent = JSON.stringify(j, null, 2); })
          .catch(e => { document.getElementById("health").textContent = "Error: " + e; });

        // Example echo request (for demo; not auto-run)
        const example = async () => {
          const r = await fetch("/api/echo", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: "Hello API!" })
          });
          document.getElementById("echo").textContent = JSON.stringify(await r.json(), null, 2);
        };

        // Uncomment to run the echo example on load:
        // example();
      </script>

      <p class="muted">Try: <code>curl -s http://localhost:{{ port }}/api/health</code></p>
      <p class="muted">Echo: <code>curl -s -H "Content-Type: application/json" -d '{"message":"hi"}' http://localhost:{{ port }}/api/echo</code></p>
    </div>
  </body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    # Reads name from form (POST) or query string (GET)
    name = (request.form.get("name") if request.method == "POST" else request.args.get("name")) or ""
    greeting = f"Hello, {name}!" if name else ""
    return render_template_string(INDEX_HTML, name=name, greeting=greeting, port=get_port())

@app.get("/api/health")
def health():
    return jsonify(
        status="ok",
        app="simple-flask-app",
        version="1.0.0",
        python=os.sys.version.split()[0]
    )

@app.post("/api/echo")
def echo():
    # Echo back JSON payload; if no JSON, return an error
    data = request.get_json(silent=True)
    if data is None:
        return jsonify(error="Expected JSON body"), 400
    return jsonify(ok=True, received=data)

@app.errorhandler(404)
def not_found(e):
    # Return JSON for API paths, simple text otherwise
    if request.path.startswith("/api/"):
        return jsonify(error="Not found", path=request.path), 404
    return "Not found", 404

if __name__ == "__main__":
    # Set FLASK_DEBUG=1 to enable debug mode
    app.run(host="0.0.0.0", port=get_port(), debug=os.environ.get("FLASK_DEBUG") == "1")