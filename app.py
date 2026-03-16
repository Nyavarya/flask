from flask import Flask, render_template, session, redirect, url_for, request
from datetime import datetime
import random

app = Flask(__name__)
app.secret_key = 'your-secret-key-here' 
zodiac_signs = [
    {'name': 'Овен', 'date': '21 марта - 19 апреля'},
    {'name': 'Телец', 'date': '20 апреля - 20 мая'},
    {'name': 'Близнецы', 'date': '21 мая - 20 июня'},
    {'name': 'Рак', 'date': '21 июня - 22 июля'},
    {'name': 'Лев', 'date': '23 июля - 22 августа'},
    {'name': 'Дева', 'date': '23 августа - 22 сентября'},
    {'name': 'Весы', 'date': '23 сентября - 22 октября'},
    {'name': 'Скорпион', 'date': '23 октября - 21 ноября'},
    {'name': 'Стрелец', 'date': '22 ноября - 21 декабря'},
    {'name': 'Козерог', 'date': '22 декабря - 19 января'},
    {'name': 'Водолей', 'date': '20 января - 18 февраля'},
    {'name': 'Рыбы', 'date': '19 февраля - 20 марта'}
]
predictions = [
    "Сегодня вас ждет неожиданная встреча",
    "Звезды благосклонны к новым начинаниям",
    "Прислушайтесь к интуиции в принятии решений",
    "День благоприятен для финансовых операций",
    "Возможны приятные сюрпризы от близких",
    "Ваша энергия сегодня на подъеме",
    "Избегайте поспешных решений",
    "Творческий потенциал достигнет максимума",
    "Ожидайте хороших новостей",
    "День подходит для путешествий",
    "Уделите время здоровью",
    "Вас ждет успех в любовных делах"
]

@app.route('/')
def index():
    return render_template('taro.html', signs=zodiac_signs)

@app.route('/horoscope')
def horoscope():
    return render_template('horoscope.html', signs=zodiac_signs)

@app.route('/sign/<sign_name>')
def sign_detail(sign_name):
    sign = next((s for s in zodiac_signs if s['name'] == sign_name), None)
    if sign:
        prediction = random.choice(predictions)
        return render_template('sign_detail.html', sign=sign, prediction=prediction)
    return redirect(url_for('index'))

@app.route('/compatibility')
def compatibility():
    return render_template('compatibility.html', signs=zodiac_signs)

@app.route('/blog')
def blog():
    return render_template('blog.html')

@app.route('/tarot')
def tarot():
    return render_template('tarot.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        session['user'] = username
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)