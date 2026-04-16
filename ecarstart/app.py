from flask import Flask, render_template
import os

app = Flask(__name__)

# 🔥 IMPORTANT: Auto reload templates
app.config['TEMPLATES_AUTO_RELOAD'] = True

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/story')
def story():
    return render_template('story.html')

@app.route('/team')
def team():
    return render_template('team.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))
    
    # 🔥 Force debug ON for local development
    app.run(host='0.0.0.0', port=port, debug=True)
