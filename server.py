from flask import Flask, jsonify, render_template

# 1. Initialize the Flask application
app = Flask(__name__)

# --- Your Curriculum Data ---
# This is the data we want to send to the student's web page.
CURRICULUM_DATA = {
  "course_id": "JAP-N5-2026",
  "module_title": "Module 1: Greetings & Introductions",
  "lessons": [
    {"word_jp": "おはようございます", "word_en": "Good morning (polite)", "type": "VOCAB"},
    {"word_jp": "こんにちは", "word_en": "Hello / Good afternoon", "type": "VOCAB"},
    {"word_jp": "さようなら", "word_en": "Goodbye", "type": "VOCAB"},
    {"grammar_point": "The Topic Particle は (wa)", "explanation_en": "Marks the topic of the sentence.", "type": "GRAMMAR"},
    {"grammar_point": "The Copula です (desu)", "explanation_en": "Functions as 'is/am/are' (polite).", "type": "GRAMMAR"}
  ]
}
# -----------------------------

# 2. Define the API endpoint to serve the data
@app.route('/api/curriculum', methods=['GET'])
def get_curriculum():
    # jsonify converts the Python dictionary into a JSON response
    return jsonify(CURRICULUM_DATA)

# 3. Define the route for the main webpage (not needed for the API, but useful for testing)
@app.route('/')
def index():
    # This tells Flask to serve the HTML file we create next
    return render_template('index.html')

# 4. Run the server
if __name__ == '__main__':
    # Setting debug=True restarts the server automatically when you save changes
    app.run(debug=True)