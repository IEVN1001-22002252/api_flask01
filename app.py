from flask import Flask, render_template, request
from math import sqrt

app = Flask(__name__)

@app.route('/')
def home():
    return "Hi my"

@app.route("/index")
def index():
    titulo = "IEVN1001"
    listado=["Python","Flask","HTML" ]
    return render_template('index.html',titulo=titulo, listado=listado)

@app.route("/aporb")
def aporb():
    return render_template("aporb.html")

@app.route("/resultado",methods=['POST'])
def resultado():
    n1=request.form.get("a")
    n2=request.form.get("b")
    return "La multiplicacion de {} por {} es {}".format(n1,n2,int(n1)*int(n2))
    


@app.route('/distancia', methods=['GET', 'POST'])
def distancia():
    resultado = None
    x1 = y1 = x2 = y2 = ""
    if request.method == 'POST':
        x1 = request.form.get('x1', type=float)
        y1 = request.form.get('y1', type=float)
        x2 = request.form.get('x2', type=float)
        y2 = request.form.get('y2', type=float)
        resultado = sqrt(((int(x2)-int(x1))**2)+((int(x2)-int(y2)**2)))
    return render_template('distancia.html', x1=x1, y1=y1, x2=x2, y2=y2, resultado=resultado)

@app.route("/figuras",methods=['GET','POST'])
def figuras():
    res = None
    fig = request.form.get('figura')
    lado = request.form.get('lado', type=int)
    base = request.form.get('base', type=int)
    altura = request.form.get('altura', type=int)
    radio = request.form.get('radio', type=int)
    if fig == 'tri':
        res=(base*altura)/2
        fig='Triangulo'
    if fig == 'cir':
        res=3.1416*(radio**2)
        fig='Circulo'
    if fig == 'rec':
        res=base*altura
        fig='Rectangulo'
    if fig == 'pen':
        res=1.720477*(lado**2)
        fig='Pentagono'
    return render_template('figuras.html',fig=fig,res=res)


@app.route('/hola')
def func():
    return "<h1>Good morning</h1>"


@app.route('/user/<string:user>')
def user(user):
    return "<h1>Hablale a tu papa {}</h1>".format(user)

@app.route("/square/<int:num>")
def square(num):
    return "<h1>El cuadrado de {} es {}</h1>".format(num,num**2)

@app.route("/repeat/<string:text>/<int:times>")
def repeat(text,times):
    return "<h1>" + "".join([text] * times) + "</h1>"

@app.route("/suma/<float:a>/<float:b>")
def suma(a,b):
    return "<h1>La suma de {} y {} es {}</h1>".format(a,b,a+b)


if __name__ == '__main__':
    app.run(debug=True)