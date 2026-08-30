import os
from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

# ----------------- ပြင်ဆင်ရန် -----------------
BOT_TOKEN = "8757540341:AAHksQv1dX1n0NSXll2D0p-DYzqzkUsy-5Q"
ADMIN_CHAT_ID = "-1004291276307"
# ----------------------------------------------

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    try:
        from_pay = request.form.get('from_pay')
        to_pay = request.form.get('to_pay')
        amount = request.form.get('amount')
        user_acc = request.form.get('user_acc')
        username = request.form.get('username')
        user_id = request.form.get('user_id')
        slip = request.files.get('slip')

        caption_text = (
            f"📥 **STMM Exchange Request အသစ်**\n\n"
            f"👤 User: @{username} (ID: `{user_id}`)\n"
            f"🔄 Exchange: **{from_pay} ➔ {to_pay}**\n"
            f"💵 ပမာဏ: **{amount} MMK**\n"
            f"📱 လက်ခံမည့် အကောင့်: `{user_acc}`\n"
        )

        if slip:
            files = {'photo': (slip.filename, slip.stream, slip.mimetype)}
            data = {'chat_id': ADMIN_CHAT_ID, 'caption': caption_text, 'parse_mode': 'Markdown'}
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"
            res = requests.post(url, data=data, files=files)
        else:
            data = {'chat_id': ADMIN_CHAT_ID, 'text': caption_text, 'parse_mode': 'Markdown'}
            url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
            res = requests.post(url, data=data)

        if res.status_code == 200:
            return jsonify({'status': 'success'})
        else:
            return jsonify({'status': 'error', 'message': res.text})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

