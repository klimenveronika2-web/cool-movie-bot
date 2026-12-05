from aiogram.filters import Command
from aiogram.types.bot_command import BotCommand
"""imports"""

START_COMMAND = Command("start")
START_BOTCOMMAND = BotCommand(command="start", description="start chat")

HELP_COMMAND = Command("help")
HELP_BOTCOMMAND = BotCommand(command="help", description="command list")

FILMS_COMMAND = Command("films")
FILMS_BOTCOMMAND = BotCommand(command="films", description="films")

ADD_FILMS_COMMAND = Command("add_films")
ADD_FILMS_BOTCOMMAND = BotCommand(command="add_films", description="add films")

SEARCH_FILM_COMMAND = Command("search_for_film_by_name")
SEARCH_FILM_BOTCOMMAND = BotCommand(command="search_for_film_by_name", description="search for film by name")

SEARCH_FILM_BY_ACTOR_COMMAND = Command("search_for_film_by_actor_name")
SEARCH_FILM_BY_ACTOR_BOTCOMMAND = BotCommand(command="search_for_film_by_actor_name",description="search for film by actor name")

bot_commands_list = [START_BOTCOMMAND, HELP_BOTCOMMAND, FILMS_BOTCOMMAND , ADD_FILMS_BOTCOMMAND , SEARCH_FILM_BOTCOMMAND , SEARCH_FILM_BY_ACTOR_BOTCOMMAND]

"""this is pretty much obvious but these are the commands"""
