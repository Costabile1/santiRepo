from flask import request, session,redirect,render_template
from datetime import datetime
from doc.model import *
from werkzeug.utils import secure_filename
import os
from doc.querys.eventos import *
from doc.querys.eventos_votos import *
from doc.querys.eventos_seguidos import *
from doc.querys.usuarios import *
from uuid import uuid4
from appConfig import config

def getRequest(diResult):
    if request.method=='POST':
        for name in request.form.to_dict().keys():
            li=request.form.getlist(name)
            print(li)
            if len(li)>1:
                diResult[name]=request.form.getlist(name)
            elif len(li)==1:
                diResult[name]=li[0]
            else:
                diResult[name]=""
    elif request.method=='GET':  
        for name in request.args.to_dict().keys():
            li=request.args.getlist(name)
            if len(li)>1:
                diResult[name]=request.args.getlist(name)
            elif len(li)==1:
                diResult[name]=li[0]
            else:
                diResult[name]=""     
 

def CrearUsuario():
    dic={}
    getRequest(dic)
    crear_usuario(dic)
    
def ValidarUsuario():
    dic={}
    getRequest(dic)
    datos = validar_datos_usuario(dic)
    if datos:
        session["usuario_id"] = datos[0][0]
        session["email"] = dic["email"]
        return True
    else:
        return False
    
def ErrorValidacion():
    return {"mensaje" : "Usuario o Contraseña Incorrecta"}

def GuardarEvento():
    dic={}
    getRequest(dic)
    dic["usuario_id"] = session["usuario_id"]
    crear_evento(dic)

def BuscarEventos():
    datos =  buscar_eventos()
    eventos=[]
    data = [dict(row) for row in datos] #transforma a un diccionario
    print(data)
    for e in data:
        usuario = obtener_usuario(e["usuario_id"])
        
        eventos.append({
            "lat": e["lat"],
            "lng": e["lng"],
            "descripcion": e["descripcion"],
            "radius": e["radius"],
            "imagen": e["imagen"],
            "usuario" : usuario[0]["alias"]
        })
    return eventos

def ObtenerCurrentUsuario():
    id=session["usuario_id"]
    usuario =  obtener_usuario(id)
    if usuario:
        return usuario
    else:
        return "no encontrado"
    

def BuscarEventosIniciadosCon(palabra):
    datos =  buscar_eventos()
    eventos=[]
    data = [dict(row) for row in datos] #transforma a un diccionario
    lista_final=[]
    for e in datos:
        if palabra in e["descripcion"]: 
            lista_final.append(e["descripcion"])
    
    return lista_final