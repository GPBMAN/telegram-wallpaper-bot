
from aiogram import Router, F 
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder, InlineKeyboardButton


help_router = Router()


@help_router.message(Command("help"))
async def handle_help_command(message: Message):
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Back to main menu",
            callback_data="main"
        )
    )
    await message.answer(
        "<b>Commands:</b>\n"
        "<i>/start</i> - Start the bot\n"
        "<i>/help</i> - Show this help message\n"
        "Type any keyword to search for wallpapers.\n\n",
        reply_markup=keyboard.as_markup(),
        parse_mode="HTML"
    )



@help_router.callback_query(F.data == "help")
async def handle_help(callback: CallbackQuery):
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text="Back to main menu",
            callback_data="main"
        )
    )
    await callback.message.edit_text(
        "<b>Commands:</b>\n"
        "<i>/start</i> - Start the bot\n"
        "<i>/help</i> - Show this help message\n"
        "Type any keyword to search for wallpapers.\n\n",
        reply_markup=keyboard.as_markup(),
        parse_mode="HTML"
    )

