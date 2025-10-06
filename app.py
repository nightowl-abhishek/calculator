# Flask app with separate template and static files
# app.py

from flask import Flask, render_template, request, jsonify
import ast

app = Flask(__name__)

ALLOWED_NODES = {
    ast.Expression, ast.BinOp, ast.UnaryOp, ast.Num, ast.Constant,
    ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod, ast.Pow,
    ast.UAdd, ast.USub, ast.Load, ast.FloorDiv
}

def safe_eval(expr: str):
    try:
        node = ast.parse(expr, mode='eval')
    except SyntaxError as e:
        raise ValueError(f"Syntax error: {e}")

    for sub in ast.walk(node):
        if not isinstance(sub, tuple(ALLOWED_NODES)):
            raise ValueError(f"Disallowed: {type(sub).__name__}")
    compiled = compile(node, '<string>', 'eval')
    return eval(compiled, {'__builtins__': {}}, {})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json(force=True)
    expr = data.get('expr', '')
    try:
        result = safe_eval(expr)
        return jsonify({'ok': True, 'result': result})
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)

# --- folder structure ---
# project/
# ├── app.py
# ├── templates/
# │   └── index.html
# └── static/
#     └── style.css
