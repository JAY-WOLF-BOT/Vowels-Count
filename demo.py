from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML template for input and output
HTML_TEMPLATE = """
<!doctype html>
<title>Vowel Counter</title>
<h2>Enter text to count vowels:</h2>
<form method="post">
  <input type="text" name="text" required>
  <input type="submit" value="Count Vowels">
</form>
{% if count is not none %}
  <h3>Vowel Count: {{ count }}</h3>
{% endif %}
"""

# Function to count vowels
def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

@app.route("/", methods=["GET", "POST"])
def index():
    count = None
    if request.method == "POST":
        input_text = request.form["text"]
        count = count_vowels(input_text)
    return render_template_string(HTML_TEMPLATE, count=count)

if __name__ == "__main__":
    app.run(debug=True)