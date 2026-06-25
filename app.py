from flask import Flask, render_template, request, jsonify
import re
 
app = Flask(__name__)
 
# Convert spoken number words to digits
def words_to_numbers(text):
    number_words = {
        "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
        "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
        "ten": "10", "eleven": "11", "twelve": "12", "thirteen": "13",
        "fourteen": "14", "fifteen": "15", "sixteen": "16", "seventeen": "17",
        "eighteen": "18", "nineteen": "19", "twenty": "20", "thirty": "30",
        "forty": "40", "fifty": "50", "sixty": "60", "seventy": "70",
        "eighty": "80", "ninety": "90", "hundred": "100"
    }
    words = text.split()
    result = []
    for word in words:
        result.append(number_words.get(word, word))
    return " ".join(result)
 
def calculate(expression):
    try:
        expression = expression.lower().strip()
        expression = words_to_numbers(expression)
 
        expression = expression.replace("plus", "+")
        expression = expression.replace("add", "+")
        expression = expression.replace("minus", "-")
        expression = expression.replace("subtract", "-")
        expression = expression.replace("times", "*")
        expression = expression.replace("multiply", "*")
        expression = expression.replace("multiplied by", "*")
        expression = expression.replace("into", "*")
        expression = expression.replace("divided by", "/")
        expression = expression.replace("divide by", "/")
        expression = expression.replace("x", "*")
 
        expression = re.sub(r'[^0-9+\-*/().\s]', '', expression).strip()
 
        if not expression:
            return None, "Could not find a valid math expression."
 
        result = eval(expression)
 
        if isinstance(result, float) and result.is_integer():
            result = int(result)
 
        return result, None
 
    except ZeroDivisionError:
        return None, "Cannot divide by zero."
    except Exception:
        return None, "Could not calculate that expression."
 
@app.route("/")
def index():
    return render_template("index.html")
 
@app.route("/calculate", methods=["POST"])
def calculate_route():
    data = request.get_json()
    expression = data.get("expression", "")
 
    if not expression:
        return jsonify({"error": "Empty expression"}), 400
 
    result, error = calculate(expression)
 
    if error:
        return jsonify({"error": error}), 400
 
    return jsonify({"result": result, "expression": expression})
 
if __name__ == "__main__":
    app.run(debug=True)
 