from flask import Flask, render_template, request
import os

app = Flask(__name__)
app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0

@app.route('/')
def home():
    techs = ['HTML', 'CSS', 'Flask', 'Python']
    name = 'Text Analyzer App'
    return render_template('home.html', techs=techs, name=name, title='Home')

@app.route('/about')
def about():
    return render_template('about.html', title='About')

@app.route('/post', methods=['GET', 'POST'])
def post():
    if request.method == 'GET':
        return render_template('post.html', title='Text Analyzer')
    
    if request.method == 'POST':
        content = request.form['content']
        
        words = content.split()
        word_count = len(words)
        char_count = len(content)
        
        return render_template(
            'result.html',
            word_count=word_count,
            char_count=char_count,
            content=content,
            title='Result'
        )

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host='0.0.0.0', port=port)
