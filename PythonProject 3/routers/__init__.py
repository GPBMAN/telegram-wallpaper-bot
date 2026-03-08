
from aiogram import Router

from .main import main_router
from .help import help_router
from .search import search_router
from .image import image_router
root_router = Router()
root_router.include_routers(
    main_router,
    help_router,
    search_router,
    image_router
)
