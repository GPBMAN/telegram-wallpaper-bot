from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton

from data import get_wallpaper, get_query


image_router = Router()


@image_router.callback_query(F.data.startswith("open_"))
async def handle_wallpaper_callback(callback: CallbackQuery):
    action, wallpaper_id, query_id = callback.data.split("_", 3)
    wallpaper = get_wallpaper(wallpaper_id)
    
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Go to",
            url=wallpaper.url
        )
    )
    keyboard.row(
        InlineKeyboardButton(
            text="Back to search results",
            callback_data=f"search_{query_id}"
        )
    )

    await callback.message.edit_text(
        text=f"<b>{wallpaper.title}</b>"
            f"<a href='{wallpaper.image}'>\u200b</a>",
        parse_mode="HTML",
        reply_markup=keyboard.as_markup()
    )
