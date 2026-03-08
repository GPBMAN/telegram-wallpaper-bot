
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton

from tools.main_search import search_wallpapers

from utils import string_to_uuid

from data import save_wallpapers, save_query, get_query


search_router = Router()


@search_router.message()
async def find_wallpaper_handler(message: Message):
    text, keyboard = get_search_menu(message.text)

    await message.reply(
        text,
        reply_markup=keyboard.as_markup()
    )
            

@search_router.callback_query(F.data.startswith("search_"))
async def find_wallpaper_handler(callback: CallbackQuery):
    query_id = callback.data.split("_", 2)[1]
    query = get_query(query_id)

    text, keyboard = get_search_menu(query)

    await callback.message.edit_text(
        text,
        reply_markup=keyboard.as_markup()
    )



def get_search_menu(query):
    wallpapers = search_wallpapers(query)

    keyboard = InlineKeyboardBuilder()

    if len(wallpapers) == 0:
        return "Sorry, I couldn't find any wallpapers for that keyword.", keyboard

    save_query(query)
    save_wallpapers(wallpapers)

    for i, wallpaper in enumerate(wallpapers):
        keyboard.row(
            InlineKeyboardButton(
                text=f"{i + 1}. {wallpaper.title} 🖼️",
                callback_data=f"open_{string_to_uuid(wallpaper.url)}_{string_to_uuid(query)}"
            )
        )

    return "Here are some wallpapers I found", keyboard