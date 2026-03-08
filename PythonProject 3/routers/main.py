
from aiogram import Router, types, F
from aiogram.filters import CommandStart, Command
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton


main_router = Router()


@main_router.message(CommandStart())
async def handle_start(message: types.Message):
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="How to use?",
            callback_data="help"
        )
    )
    

    await message.answer(
        f"Hello, <b>{message.from_user.first_name}</b>! "
        f"\n\nI'm Wallpaper bot",
        parse_mode="HTML",
        reply_markup=keyboard.as_markup()
    )


@main_router.callback_query(F.data == "main")
async def handle_start(callback: types.CallbackQuery):
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="How to use?",
            callback_data="help"
        )
    )

    await callback.message.edit_text(
        f"Hello, <b>{callback.from_user.first_name}</b>! "
        f"\n\nI'm Wallpaper bot💀",
        parse_mode="HTML",
        reply_markup=keyboard.as_markup()
    )
