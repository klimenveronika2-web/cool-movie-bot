import asyncio
from aiogram import Bot, Dispatcher, html , F
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from keyboards import create_keyboard_reply
from commands import bot_commands_list , START_COMMAND,HELP_COMMAND , FILMS_COMMAND , ADD_FILMS_COMMAND , SEARCH_FILM_COMMAND , SEARCH_FILM_BY_ACTOR_COMMAND
from data import get_films
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from aiogram.types import Message, KeyboardButton, CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from states import FilmState,SearchFilmState, SearchActorState
import logging
from DO_NOT_OPEN_THIS_TOKEN_THING import BOT_TOKEN
"""imports"""

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s | %(filename)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("bot_logging.log", "w", encoding="utf-8")])
logger = logging.getLogger(__name__)

dp = Dispatcher()

"""starting bot command that the bot will work perfectly fine without"""
@dp.message(START_COMMAND)
async def start_command_func(message: Message) -> None:
    logging.info("User typed /start_command")
    await message.answer(f"Hello, \"{message.from_user.username}\"" , reply_markup=create_keyboard_reply())

"""help command that will tell you what each command does"""
@dp.message(HELP_COMMAND)
async def help_command(message: Message) -> str:
    await message.answer("Start command greets you\nHelp command shows you this\nFilms command shows you the films\nAdd films command lets you add films\nSearch for film by name lets you type in a name of a film to look for it\nSearch for film by actor name lets you type in an actor name and check if it is in any films")

"""this command lets you search for a film by typing in an actor which is in it"""
@dp.message(SEARCH_FILM_BY_ACTOR_COMMAND)
async def search_film_by_actor(message: Message, state: FSMContext) -> str:
    logging.info("User typed /search_film_by_actor_command")
    await state.set_state(SearchActorState.search_by_actor)
    await message.answer("Type in actor name:")

@dp.message(SearchActorState.search_by_actor)
async def search_actor_result(message: Message, state: FSMContext) -> str:
    actor_name = message.text.strip().lower()
    data = get_films()
    found_films = []
    for film in data:
        for actor in film["actors"]:
            if actor_name in actor.lower():
                found_films.append(film)
                break
    if found_films:
        for film in found_films:
            await message.answer(f"{film['name']}\n"f"Rating: {film['rating']}\n"f"Year: {film['year']}\n"f"Genre: {film['genre']}\n"f"Actors: {', '.join(film['actors'])}\n"f"Description: {film['description']}")
    else:
        await message.answer("No films found with this actor.")
    await state.clear()

"""command that lets you see all your films"""
@dp.message(FILMS_COMMAND)
async def film_command(message: Message) -> str:
    logging.info("User typed /films_command")
    data = get_films()
    text = ""
    for i, film in enumerate(data, start=1):
        text += f"{i}. {film['name']}\n"
    await message.answer(text)

"""command lets you add films of your choice"""
@dp.message(ADD_FILMS_COMMAND)
async def add_film_handler(message: Message, state: FSMContext) -> str:
    logging.info("User typed /add_films_command")
    await state.set_state(FilmState.name)
    await message.answer("Movie name:")

"""doubled one since im scared to touch it and it works already"""
@dp.message(ADD_FILMS_COMMAND)
async def add_film_handler(message: Message, state: FSMContext) -> str:
    logging.info("User typed /start_command2")
    await state.clear()
    await state.set_state(FilmState.name)
    await message.answer("Movie name:")

@dp.message(FilmState.name)
async def add_film_name(message: Message, state: FSMContext) -> str:
    await state.update_data(name=message.text)
    await state.set_state(FilmState.rating)
    await message.answer("Movie rating:")

@dp.message(FilmState.rating)
async def add_film_rating(message: Message, state: FSMContext) -> int:
    await state.update_data(rating=float(message.text))
    await state.set_state(FilmState.actors)
    await message.answer("Movie actors (separate names with commas):")

@dp.message(FilmState.actors)
async def add_film_actors(message: Message, state: FSMContext) -> str:
    actors = [actor.strip() for actor in message.text.split(",")]
    await state.update_data(actors=actors)
    await state.set_state(FilmState.genre)
    await message.answer("Movie genre:")

@dp.message(FilmState.genre)
async def add_film_genre(message: Message, state: FSMContext) -> str:
    await state.update_data(genre=message.text)
    await state.set_state(FilmState.description)
    await message.answer("Movie description:")

@dp.message(FilmState.description)
async def add_film_description(message: Message, state: FSMContext) -> str:
    await state.update_data(description=message.text)
    await state.set_state(FilmState.year)
    await message.answer("Movie year:")

@dp.message(FilmState.year)
async def add_film_year(message: Message, state: FSMContext) -> int:
    await state.update_data(year=int(message.text))
    await state.set_state(FilmState.poster)
    await message.answer("Movie poster (link):")

@dp.message(FilmState.poster)
async def add_film_poster(message: Message, state: FSMContext) -> str:
    await state.update_data(poster=message.text)
    film = await state.get_data()
    data = get_films()
    data.append(film)
    with open("data.json", "w", encoding="utf-8") as file:
        import json
        json.dump(data, file, indent=4, ensure_ascii=False)
    await message.answer("Movie added successfully.")
    await state.clear()

"""command that lets you search if you have a specific film or not (works with lowercase(i tried))"""
@dp.message(SEARCH_FILM_COMMAND)
async def search_film_command(message: Message, state: FSMContext) -> str:
    logging.info("User typed /search_film_command")
    await state.set_state(SearchFilmState.search_by_name)
    await message.answer("Type in movie name:")

@dp.message(SearchFilmState.search_by_name)
async def process_search_film(message: Message, state: FSMContext) -> str:
    movie_name = message.text.strip().lower()
    data = get_films()
    for film in data:
        if movie_name == film["name"].strip().lower():
            await message.answer(f"{film['name']}\n"f"{film['description']}\n"f"Rating: {film['rating']}\n"f"Year: {film['year']}\n"f"Genre: {film['genre']}\n"f"Actors: {film['actors']}\n")
            await state.clear()
            return
    await message.answer("Movie not found.")
    await state.clear()

"""thing that handles stuff if it doesnt get catched by the files above"""
@dp.message()
async def all_message(message: Message) -> str:
    data = get_films()
    for film in data:
        if message.text == film["name"]:
            await message.answer(f"{film['name']}\n"f"{film['description']}\n"f"Rating: {film['rating']}\n"f"{film['year']}\n"f"{film['genre']}\n"f"{film['actors']}\n"f"{film['poster']}")
            break
    else:
        await message.answer("Movie not found.")
async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await bot.set_my_commands(bot_commands_list)
    await dp.start_polling(bot)
if __name__ == "__main__":
    asyncio.run(main())
"""the end"""