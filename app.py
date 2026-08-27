from flask import Flask, render_template, request, jsonify
from langchain_rag import LangchainRAG

app = Flask(__name__)
rag_engine = LangchainRAG(csv_path='data/schemes.csv' )

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    question = data.get('q', '')
    result = rag_engine.run(question) 
    if isinstance(result, dict): 
        answer = result.get('generated_en', 'Sorry, I couldnot find the answer')
    else:
        answer = str(result)
    return {'answer': answer}

if __name__=='__main__':
    app.run(host='0.0.0.0', port=5000)
