# flask_app/app.py

from flask import Flask, render_template_string, request
from chat_ai.client import get_response
from chat_ai.utils import format_response, summarize_text

app = Flask(__name__)

# HTML template with Bootstrap styling
# ...existing code...
# ...existing code...
HTML_TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>AI-Powered Web Assistant</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.1/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/icon?family=Material+Icons" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/sweetalert2@11"></script>
    <style>
        .chat-box { max-width: 700px; margin: auto; }
        .chat-message { margin-bottom: 1rem; display: flex; align-items: flex-start; }
        .user-msg { background: #e3f2fd; border-radius: 15px 15px 0 15px; margin-left: auto; }
        .ai-msg { background: #fff3e0; border-radius: 15px 15px 15px 0; margin-right: auto; }
        .avatar { width: 40px; height: 40px; border-radius: 50%; margin-right: 10px; }
        .material-icons { vertical-align: middle; }
        .spinner-border { display: none; }
    </style>
</head>
<body class="bg-light">
<div class="container mt-5 chat-box">
    <h1 class="mb-4 text-center"><span class="material-icons text-primary" style="font-size:40px;">smart_toy</span> AI-Powered Web Assistant</h1>
    <form method="post" id="chatForm" autocomplete="off">
        <div class="input-group mb-3">
            <textarea class="form-control" name="prompt" id="prompt" rows="2" placeholder="Type your query here..." required>{{ prompt }}</textarea>
            <button type="submit" class="btn btn-primary"><span class="material-icons">send</span></button>
        </div>
        <div class="text-center">
            <div class="spinner-border text-primary" role="status" id="loadingSpinner">
                <span class="visually-hidden">Loading...</span>
            </div>
        </div>
    </form>
    <div id="chatArea">
        {% if prompt %}
        <div class="chat-message user-msg p-3 shadow-sm">
            <img src="https://i.pravatar.cc/40?u=user" class="avatar" alt="User">
            <div>
                <strong>You:</strong> {{ prompt }}
            </div>
        </div>
        {% endif %}
        {% if response %}
        <div class="chat-message ai-msg p-3 shadow-sm">
            <span class="material-icons avatar" style="background:#fff3e0;padding:5px;">smart_toy</span>
            <div>
                <strong>AI:</strong> {{ response }}
            </div>
        </div>
        {% endif %}
    </div>
</div>
<script>
    const form = document.getElementById('chatForm');
    const spinner = document.getElementById('loadingSpinner');
    form.addEventListener('submit', function(e) {
        const prompt = document.getElementById('prompt').value.trim();
        if (!prompt) {
            e.preventDefault();
            Swal.fire({
                icon: 'warning',
                title: 'Empty Query',
                text: 'Please enter a query before sending!',
                confirmButtonColor: '#3085d6'
            });
            return false;
        }
        spinner.style.display = 'inline-block';
    });
    window.onload = function() {
        spinner.style.display = 'none';
        document.getElementById('prompt').focus();
    };
</script>
</body>
</html>
"""
# ...existing code...
@app.route("/", methods=["GET", "POST"])
def index():
    prompt = ""
    ai_response = ""
    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()
        if prompt:
            data = get_response(prompt)
            ai_response = format_response(data)
        else:
            ai_response = "⚠️ Please enter a query."
    return render_template_string(HTML_TEMPLATE, prompt=prompt, response=ai_response)

if __name__ == "__main__":
    app.run(debug=True)
