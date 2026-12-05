from flask import Flask, request, redirect, url_for
import csv
import os

app = Flask(__name__)
CSV_FILE = 'votes.csv'

# Создаём CSV, если нет
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Имя', 'Пицца'])

@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        if name:
            return redirect(url_for('quiz', name=name))
    return '''
    <!DOCTYPE html>
    <html lang="ru">
    <head>
      <meta charset="UTF-8">
      <title>Крутим-вертим: регистрация</title>
      <style>
        body {
          font-family: 'Segoe UI', Tahoma, Geneva, sans-serif;
          background: linear-gradient(135deg, #2d3436 0%, #0f172a 100%);
          height: 100vh;
          margin: 0;
          display: flex;
          justify-content: center;
          align-items: center;
          color: white;
        }
        .card {
          background: rgba(255, 255, 255, 0.92);
          padding: 30px;
          border-radius: 12px;
          box-shadow: 0 10px 40px rgba(0,0,0,0.5);
          text-align: center;
          max-width: 400px;
          width: 90%;
        }
        h1 { color: #ffeaa7; margin: 0 0 16px 0; font-size: 24px; text-shadow: 0 2px 4px rgba(0,0,0,0.3); }
        p { color: #bdc3c7; margin-bottom: 20px; }
        input {
          padding: 14px;
          width: 80%;
          font-size: 16px;
          border: 2px solid #dfe6e9;
          border-radius: 8px;
          outline: none;
        }
        input:focus { border-color: #00b894; }
        button {
          padding: 14px 28px;
          font-size: 16px;
          background: #d63031;
          color: white;
          border: none;
          cursor: pointer;
          border-radius: 8px;
          transition: all 0.2s;
          font-weight: 600;
        }
        button:hover { background: #c0392b; transform: scale(1.03); }
      </style>
    </head>
    <body>
      <div class="card">
        <h1>🍕 Крутим-вертим</h1>
        <p>Как тебя зовут?</p>
        <form method="post">
          <input type="text" name="name" placeholder="Твоё имя" required>
          <button type="submit">Съесть пиццу 🍕</button>
        </form>
      </div>
    </body>
    </html>
    '''

@app.route('/quiz/<name>', methods=['GET', 'POST'])
def quiz(name):
    # Оставили только 5 пицц — чтобы не обрезалось и было компактно
    pizzas = [
        "Добрая пицца 😊🍕",
        "Грустная пицца 😫🍕",
        "Богатая пицца  👑🍕",
        "Абициозная пицца ⚡️🍕",
        "БДСМ пицца 😈🍕",
        "Задумчивая пицца🤔🍕",
        "Сигма пицца 🔥🍕"
    ]

    if request.method == 'POST':
        pizza = request.form.get('pizza')
        if pizza:
            with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow([name, pizza])
            return redirect(url_for('results'))

    options_html = ''.join(
        f'<button type="submit" name="pizza" value="{p}" class="pizza-btn">{p}</button>'
        for p in pizzas
    )

    return f'''
    <!DOCTYPE html>
    <html lang="ru">
    <head>
      <meta charset="UTF-8">
      <title>Какая ты пицца?</title>
      <style>
        body {{
          font-family: 'Segoe UI', Tahoma, Geneva, sans-serif;
          background-color: #111827;
          margin: 0;
          padding: 20px;
          color: #dfe6e9;
        }}
        .quiz-card {{
          background: rgba(255, 255, 255, 0.96);
          padding: 30px;
          border-radius: 12px;
          box-shadow: 0 10px 30px rgba(0,0,0,0.4);
          text-align: center;
          max-width: 500px;
          width: 100%;
          margin: 0 auto;
        }}
        h2 {{ color: #d63031; font-size: 22px; margin-bottom: 12px; }}
        .subtitle {{ color: #636e72; margin-bottom: 20px; font-size: 15px; }}
        
        /* Кнопки теперь в сетке — не вылезают за экран */
        .buttons-grid {{
          display: grid;
          grid-template-columns: 1fr;
          gap: 10px;
        }}
        @media (min-width: 480px) {{
          .buttons-grid {{ grid-template-columns: repeat(2, 1fr); }}
        }}
        @media (min-width: 640px) {{
          .buttons-grid {{ grid-template-columns: repeat(3, 1fr); }}
        }}

        .pizza-btn {{
          padding: 14px;
          background: #fff;
          border: 1px solid #dfe6e9;
          border-radius: 8px;
          color: #2d3436;
          cursor: pointer;
          text-align: left;
          transition: all 0.2s ease;
          font-size: 15px;
          line-height: 1.4;
        }}
        .pizza-btn:hover {{
          border-color: #00b894;
          transform: translateY(-2px);
          box-shadow: 0 4px 12px rgba(0,0,0,0.1);
          background: #f8f9fa;
        }}
        .exit-btn {{
          margin-top: 20px;
          padding: 10px 20px;
          background: transparent;
          color: #636e72;
          border: 1px solid #636e72;
          border-radius: 6px;
          cursor: pointer;
          font-size: 14px;
        }}
        .exit-btn:hover {{ color: white; border-color: white; }}
      </style>
    </head>
    <body>
      <div class="quiz-card">
        <h2>Привет, {name}! 🍕</h2>
        <p class="subtitle">Выбери свою пиццу</p>
        <form method="post">
          <div class="buttons-grid">
            {options_html}
          </div>
          <button type="submit" style="display:none;"></button>
        </form>
        <button type="button" class="exit-btn" onclick="window.location.href='/'">✕ Вернуться к регистрации</button>
      </div>
    </body>
    </html>
    '''

@app.route('/results')
def results():
    # ИСПРАВЛЕНО: сразу задаём пустой список — теперь справа от "=" есть выражение
    rows = []
    
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            rows = list(reader)
    
    votes = rows[1:] if len(rows) > 1 else []

    votes_html = ''
    for v in votes:
        name_val = v[0] if len(v) > 0 else "Аноним"
        pizza_val = v[1] if len(v) > 1 else "Не выбрано"
        votes_html += f'<div style="margin:10px 0; padding:12px; background:#2d3436; color:#dfe6e9; border-radius:8px; border-left:3px solid #d63031; font-size:15px;">{name_val} выбрал: <b style="color:white;">{pizza_val}</b></div>'

    return f'''
    <!DOCTYPE html>
    <html lang="ru">
    <head>
      <meta charset="UTF-8">
      <title>Результаты опроса</title>
      <style>
        body {{
          font-family: 'Segoe UI', Tahoma, Geneva, sans-serif;
          background: #111827;
          margin: 0;
          padding: 20px;
          color: #dfe6e9;
        }}
        .container {{
          max-width: 600px;
          margin: 0 auto;
          background: #1f2937;
          padding: 30px;
          border-radius: 12px;
          box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        }}
        h1 {{ color: #fff; margin-top: 0; }}
        a {{ color: #d63031; text-decoration: none; font-weight: 600; }}
        a:hover {{ text-decoration: underline; }}
      </style>
    </head>
    <body>
      <div class="container">
        <h1>Кто какую пиццу выбрал 🍕</h1>
        {votes_html if votes_html else '<p style="color:#636e72;">Пока никто не голосовал.</p>'}
        <p style="margin-top:20px;"><a href="/">Вернуться к регистрации</a></p>
      </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
  if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)


