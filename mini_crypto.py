from flask import Flask, render_template_string

app = Flask(__name__)

@app.route('/')
def home():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Crypto Manager</title>
            <style>
                body { font-family: Arial; text-align: center; padding: 50px; }
                h1 { color: #2c3e50; }
            </style>
        </head>
        <body>
            <h1>Crypto Manager работает!</h1>
            <p>Базовая версия для начала работы</p>
        </body>
        </html>
    ''')

if __name__ == '__main__':
    app.run()
