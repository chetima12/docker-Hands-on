import os
import psycopg2
from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

# Connexion à PostgreSQL via variables d'environnement
conn = psycopg2.connect(
    host=os.environ.get('DB_HOST', 'db'),
    database=os.environ.get('DB_NAME', 'appdb'),
    user=os.environ.get('DB_USER', 'user'),
    password=os.environ.get('DB_PASSWORD', 'password')
)

# Création de la table si elle n'existe pas
with conn.cursor() as cur:
    cur.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id SERIAL PRIMARY KEY,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        content = request.form.get('content')
        with conn.cursor() as cur:
            cur.execute('INSERT INTO messages (content) VALUES (%s)', (content,))
            conn.commit()
        return redirect(url_for('index'))
    
    with conn.cursor() as cur:
        cur.execute('SELECT content, created_at FROM messages ORDER BY id DESC LIMIT 10')
        messages = cur.fetchall()
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)