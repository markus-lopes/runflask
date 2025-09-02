# app/hello/routes.py
from flask import Blueprint
# Cria um objeto Blueprint. 'hello' é o nome do blueprint.
hello_bp = Blueprint('hello', __name__)
# Define uma rota dentro deste blueprint.
@hello_bp.route('/')
def index1():
    return "Hello, World!"

@hello_bp.route('/sobre')
def index2():
    return "Olá, Markus"
