from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>App Docker - Lionel</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', sans-serif;
            background: #0f0f1a;
            color: #fff;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .card {
            background: #1a1a2e;
            border: 1px solid #00d4ff33;
            border-radius: 16px;
            padding: 40px 60px;
            text-align: center;
            box-shadow: 0 0 40px #00d4ff22;
        }
        h1 { color: #00d4ff; font-size: 2rem; margin-bottom: 10px; }
        p { color: #aaa; font-size: 1rem; margin-top: 10px; }
        .badge {
            display: inline-block;
            margin-top: 20px;
            background: #00d4ff22;
            color: #00d4ff;
            padding: 6px 18px;
            border-radius: 20px;
            font-size: 0.85rem;
            border: 1px solid #00d4ff55;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>🐳 Application Dockerisée</h1>
        <p>Bonjour à tous, ceci est une simple application</p>
        <p>conteneurisée avec Docker par <strong>Lionel</strong> !</p>
        <div class="badge">✅ Flask · Docker · Keyce 2026</div>
    </div>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
