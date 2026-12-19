from flask import Flask
from config import Config

# Routes
from routes.auth_routes import auth_bp
from routes.visitor_routes import visitor_bp
from routes.customer_routes import customer_bp
from routes.admin_routes import admin_bp
from routes.delivery_routes import delivery_bp
from routes.report_routes import report_bp


def create_app():
    app = Flask(
        __name__,
        template_folder="../frontend",       # serve existing frontend HTML
        static_folder="../frontend",         # serve css/js from frontend
        static_url_path=""
    )
    app.config.from_object(Config)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(visitor_bp)
    app.register_blueprint(customer_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(delivery_bp)
    app.register_blueprint(report_bp)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="127.0.0.1", port=5000)