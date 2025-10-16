from flask import Flask, render_template, request

app = Flask(__name__)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return 'Underweight', 'blue'
    elif 18.5 <= bmi < 24.9:
        return 'Normal', 'green'
    elif 25 <= bmi < 29.9:
        return 'Overweight', 'orange'
    else:
        return 'Obese', 'red'

@app.route('/', methods=['GET', 'POST'])
def index():
    bmi = None
    category = None
    color = None
    if request.method == 'POST':
        try:
            height = float(request.form['height']) / 100
            weight = float(request.form['weight'])
            bmi = round(weight / (height ** 2), 2)
            category, color = get_bmi_category(bmi)
        except Exception:
            bmi = None
            category = 'Invalid input'
            color = 'gray'
    return render_template('index.html', bmi=bmi, category=category, color=color)

if __name__ == '__main__':
    app.run(debug=True)
