from flask import Blueprint

main_bp = Blueprint('main', __name__)

@main_bp.route('/health')
def health():
    return {'message': 'GetPump API is running!'}