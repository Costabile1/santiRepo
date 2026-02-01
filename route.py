from flask import render_template
from flask import jsonify
from controller import *
from controller import getRequest

import json
def route(app):

    @app.route("/")
    @app.route("/home")
    @app.route("/Principal")
    def home():
        return render_template('PaginaPrincipal.html', session = session)
    
    @app.route("/buscar",  methods=["GET"] )
    def buscador():
        palabra = request.args.get("palabra")
        listaBusqueda = BuscarEventosIniciadosCon(palabra)
        print(listaBusqueda)
        return jsonify(listaBusqueda)
    
    @app.route("/Principal/Guardar",  methods=["GET"])
    def PrincipalGuardar():
        GuardarEvento()
        return redirect("/home")
    
    @app.route("/api/eventos")
    def cargarEventos():
        eventos = BuscarEventos()
        eventosJson = jsonify(eventos)
        print(json.dumps(eventos, indent=2, ensure_ascii=False))
        return eventosJson
    
    @app.route("/Registro")
    def Registro():
        return render_template('Registro.html')
    
    @app.route("/Registo/Guardar", methods=["POST"])
    def RegistroGuardar():
        CrearUsuario()
        return redirect("/home")
    
    
    @app.route("/Login")
    def Login():
        return render_template('Login.html')
    
    @app.route("/Login/Guardar", methods=["POST"])
    def LoginGuardar():
        if(ValidarUsuario()):
            return redirect("/home")
        else:
            return render_template("Login.html", error= ErrorValidacion())
    
    ##def formulario():
    ##    dicRequest = []
    ##    getRequest(dicRequest)
    ##    guardarRequest(dicRequest)
    
    @app.route('/<name>')            # dinámico
    def general(name):
        return 'Pagina "{}" no encontrada, salame'.format(name)