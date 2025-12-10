from flask import Flask
from config import Config
import data

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # BLUEPRINTS
    from .main import main_bp
    from .blog import blog_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(blog_bp, url_prefix="/blog")

    # GLOBAL TEMPLATE VARIABLES (DRY)
    @app.context_processor
    def inject_globals():
        return {
            "name": data.OWNER_NAME,
            "menu": data.NAV_MENU,
            "socials": data.SOCIAL_LINKS,
            "year": 2025,
            "resume_pdf": data.RESUME_PDF  # ⭐ ADD THIS
        }

    return app
