from flask import Flask, request, render_template_string

app = Flask(__name__)

books = [
    {"title": "Atomic Habits", "author": "James Clear", "description": "A book about building good habits and breaking bad ones."},
    {"title": "Ikigai", "author": "Hector Garcia", "description": "A book about finding purpose and living a happy life."},
    {"title": "Rich Dad Poor Dad", "author": "Robert Kiyosaki", "description": "A book about financial education and money mindset."}
]

@app.route('/')
def home():
    return render_template_string("""
                                  <style>
body { font-family: Arial; text-align: center; }
input { padding: 10px; width: 250px; }
button { padding: 10px; }
</style>
    <h1>📚 Book AI</h1>

    <h2>Books:</h2>
    <ul>
    {% for b in books %}
        <li>
<b>{{b.title}}</b> - {{b.author}}<br>
{{b.description}}
</li>
    {% endfor %}
    </ul>

    <form method="post" action="/ask">
    <input name="question" placeholder="Ask something">
    <button type="submit">Ask</button>
</form>

<br>

<form method="post" action="/recommend">
    <button type="submit">✨ Recommend Me a Book</button>
</form>

    {% if answer %}
        <h3>{{answer}}</h3>
    {% endif %}
    """, books=books)

@app.route('/ask', methods=['POST'])
def ask():
    q = request.form['question'].lower()

    answer = "Sorry, I couldn't find an answer."

    if "habit" in q:
        answer = "📘 Atomic Habits by James Clear focuses on building small daily habits that lead to big improvements over time."
    elif "purpose" in q:
        answer = "Ikigai is about finding purpose and living a meaningful life."
    elif "money" in q or "finance" in q:
        answer = "Rich Dad Poor Dad teaches financial education and money mindset."
    else:
        answer = "This app suggests books based on habits, purpose, and finance."

    return render_template_string("""
<form method="post" action="/ask">
    <input name="question">
    <button type="submit">Ask</button>
</form>

<br>

<form method="post" action="/recommend">
    <button type="submit">✨ Recommend Me a Book</button>
</form>

<h3>{{answer}}</h3>
""", answer=answer)

@app.route('/recommend', methods=['POST'])
def recommend():
    import random

    book = random.choice(books)

    answer = f"📚 We recommend '{book['title']}' by {book['author']}. {book['description']}"

    return render_template_string("""
    <h2>Recommendation</h2>
    <p>{{answer}}</p>

    <br>
    <a href="/">⬅ Go Back</a>
    """, answer=answer)
app.run(debug=True)