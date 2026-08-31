import os
import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ----------------------------------------------------

BOT_TOKEN = os.environ.get("8757540341:AAHksQv1dX1n0NSXll2D0p-DYzqzkUsy-5Q")
CHAT_ID = "-1004291276307"
# ----------------------------------------------------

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
        user_id = request.form.get('user_id', 'Unknown')
        username = request.form.get('username', 'No Username')

        slip_file = request.files.get('slip')

        # Telegram သို့ ပို့မည့် စာသား
        caption = (
            f"📥 **STMM Exchange Request**\n\n"
            f"👤 **User:** @{username} (ID: `{user_id}`)\n"
            f"🔄 **Exchange:** {from_pay} ➡️ {to_pay}\n"
            f"💰 **Amount:** {amount} MMK\n"
            f"📱 **User Acc:** `{user_acc}`\n"
        )

        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendPhoto"

        if slip_file:
            files = {'photo': (slip_file.filename, slip_file.read(), slip_file.content_type)}
            data = {'chat_id': CHAT_ID, 'caption': caption, 'parse_mode': 'Markdown'}
            
            response = requests.post(url, data=data, files=files, timeout=10)
            res_data = response.json()

            if not res_data.get('ok'):
                print("Telegram API Error:", res_data)
                return jsonify({'status': 'error', 'message': res_data.get('description', 'Telegram Error')}), 400

        return jsonify({'status': 'success', 'message': 'Request submitted successfully!'})

    except Exception as e:
        print("Server Exception:", str(e))
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
    
