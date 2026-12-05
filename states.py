from aiogram.fsm.state import State, StatesGroup
class FilmState(StatesGroup):
    name = State()
    rating = State()
    actors = State()
    genre = State()
    description = State()
    year = State()
    poster = State()
"""main class"""

class SearchFilmState(StatesGroup):
    search_by_name = State()
"""search film state"""
    
class SearchActorState(StatesGroup):
    search_by_actor = State()
"""search actor state"""