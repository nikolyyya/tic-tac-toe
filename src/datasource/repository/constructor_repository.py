from sqlalchemy import select, update

from datasource.mapper.game_mapper import domain_to_datasource, datasource_to_domain
from datasource.model.game import Game as DatasourceGame


def _available_for(user_id):
    return (
        DatasourceGame.mode == "player",
        DatasourceGame.status == "wait 2 player",
        DatasourceGame.player_o_id.is_(None),
        DatasourceGame.player_x_id != user_id,
    )


class GameRepository:
    def __init__(self, session_factory):
        self.session_factory = session_factory

    def save(self, domain_game):
        datasource_game = domain_to_datasource(domain_game)
        with self.session_factory() as db:
            db.merge(datasource_game)
            db.commit()

    def get(self, id):
        with self.session_factory() as db:
            game = db.get(DatasourceGame, id)
            if game:
                return datasource_to_domain(game)
            return None

    def get_available_games(self, user_id):
        query = select(DatasourceGame).where(*_available_for(user_id))
        with self.session_factory() as db:
            return [datasource_to_domain(game) for game in db.scalars(query)]

    def join_waiting_game(self, game_id, user_id):
        query = (
            update(DatasourceGame)
            .where(DatasourceGame.id == game_id, *_available_for(user_id))
            .values(player_o_id=user_id, status="move x")
            .returning(DatasourceGame)
        )
        with self.session_factory() as db:
            row = db.scalars(query).one_or_none()
            if row is None:
                return None
            game = datasource_to_domain(row)
            db.commit()
            return game
