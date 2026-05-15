from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <body style="font-family:sans-serif; text-align:center; padding-top:10%;">
        <h1 style="color:#4f46e5; font-size: 3rem;">My Python Website</h1>
        <p style="color:#4b5563; font-size: 1.2rem;">I built this entirely using the Windows Command Prompt!</p>
        <div style="margin-top: 20px; color: #10b981; font-weight: bold;">✓ Status: Running Perfectly</div>
    </body>
    """

if __name__ == '__main__':
    app.run(debug=True)