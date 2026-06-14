import os
from flask import Flask, render_template_string, send_from_directory, abort

app = Flask(__name__)

# Путь к текущей директории приложения
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    """
    Рендерит основной интерфейс платформы.
    Шаблон считывается из локального файла index.html.
    """
    html_path = os.path.join(BASE_DIR, 'index.html')
    if not os.path.exists(html_path):
        return "Ошибка: Файл index.html не найден в текущей директории приложения.", 404
        
    with open(html_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
    return render_template_string(html_content)

@app.route('/data.js')
def serve_data():
    """
    Динамически отдает файл данных курса data.js.
    Это связывает Python-бэкенд с существующей базой уроков.
    """
    data_path = os.path.join(BASE_DIR, 'data.js')
    if not os.path.exists(data_path):
        # Если файла нет, возвращаем информативную ошибку для удобства отладки
        return (
            "console.error('Ошибка: Файл data.js не найден рядом с app.py. "
            "Пожалуйста, скопируйте его в директорию сервера.');", 
            200, 
            {'Content-Type': 'application/javascript'}
        )
    return send_from_directory(BASE_DIR, 'data.js', mimetype='application/javascript')

if __name__ == '__main__':
    print("*" * 60)
    print(" HSK Road to HSK3 — Сервер успешно запущен на Python Flask!")
    print(" Адрес для открытия в браузере: http://127.0.0.1:5000")
    print(" Убедитесь, что файлы index.html и data.js лежат в той же папке!")
    print("*" * 60)
    app.run(host='127.0.0.1', port=5000, debug=True)