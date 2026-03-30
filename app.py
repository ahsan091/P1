from flask import Flask, render_template
from config import Config
from utils.db import init_app as init_db_app

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    Config.init_app(app)
    init_db_app(app)

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp
    from routes.tickets import tickets_bp
    from routes.profile import profile_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(tickets_bp)
    app.register_blueprint(profile_bp)
    app.register_blueprint(admin_bp)

    @app.route('/')
    def landing():
        return render_template('landing.html')

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
