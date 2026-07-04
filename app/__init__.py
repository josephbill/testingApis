from flask import Flask


def create_app(config_name="development"):
    """Application factory.

    config_name: "development" (default) or "testing".
    Using a factory (instead of a module-level `app = Flask(...)`) means
    tests can spin up a fresh, isolated app instance instead of reusing
    whatever the running server has configured.
    """
    app = Flask(__name__)
    app.config["TESTING"] = config_name == "testing"

    from app.routes import bp
    app.register_blueprint(bp)

    return app
