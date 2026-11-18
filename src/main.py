from web.module.flask_app import app, auth_bp
from datasource.database import Base, engine
from datasource.model.game import Game as DatasourceGame # noqa: F401
from datasource.model.user import User as DatasourceUser # noqa: F401
import web.route.game_route # noqa: F401
import web.route.auth_route #noqa: F401


if __name__ == ("__main__"):
    app.register_blueprint(auth_bp, url_prefix='/auth')
    Base.metadata.create_all(bind=engine)
    app.run(debug=True)
    