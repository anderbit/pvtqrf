"""Точка входа в приложение"""
import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from config.config import Config
from handlers import router, set_vertex_ai_service
from utils.vertex_ai import create_vertex_ai_service


# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=getattr(logging, Config.LOG_LEVEL),
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


async def main():
    """Основная функция для запуска бота"""
    try:
        # Проверяем конфигурацию
        Config.validate()
    except ValueError as e:
        logger.error(str(e))
        sys.exit(1)
    
    # Инициализируем Vertex AI, если он включен
    vertex_ai_service = None
    if Config.VERTEX_AI_ENABLED:
        logger.info("Инициализация Vertex AI...")
        try:
            vertex_ai_service = create_vertex_ai_service(
                project_id=Config.GOOGLE_CLOUD_PROJECT,
                location=Config.GOOGLE_CLOUD_LOCATION,
                model_name=Config.VERTEX_AI_MODEL,
                credentials_path=Config.GOOGLE_APPLICATION_CREDENTIALS if Config.GOOGLE_APPLICATION_CREDENTIALS else None
            )
            if vertex_ai_service:
                logger.info("Vertex AI успешно инициализирован!")
                set_vertex_ai_service(vertex_ai_service)
            else:
                logger.warning("Не удалось инициализировать Vertex AI, используется режим с предустановленными фразами")
                set_vertex_ai_service(None)
        except Exception as e:
            logger.error(f"Ошибка при инициализации Vertex AI: {e}")
            logger.warning("Продолжаем работу без Vertex AI, используется режим с предустановленными фразами")
            set_vertex_ai_service(None)
    else:
        logger.info("Vertex AI отключен, используется режим с предустановленными фразами")
        set_vertex_ai_service(None)
    
    # Создаём бота и диспетчер
    bot = Bot(
        token=Config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    dp = Dispatcher()
    
    # Регистрируем роутеры
    dp.include_router(router)
    
    # Проверяем и удаляем вебхук (если был установлен)
    try:
        webhook_info = await bot.get_webhook_info()
        if webhook_info.url:
            logger.warning(f"Обнаружен активный вебхук: {webhook_info.url}")
            logger.info("Удаляем вебхук для перехода на polling...")
            await bot.delete_webhook(drop_pending_updates=True)
            logger.info("Вебхук успешно удалён")
        else:
            logger.info("Вебхук не установлен, используем polling")
    except Exception as e:
        logger.error(f"Ошибка при проверке вебхука: {e}")
    
    # Запускаем бота
    ai_mode = "с Vertex AI" if vertex_ai_service else "с предустановленными фразами"
    logger.info("Бот запущен и готов к работе!")
    logger.info(f"Режим работы: {ai_mode}")
    logger.info("Используется режим polling - бот должен быть запущен постоянно")
    print("=" * 50)
    print("Бот запущен и готов к работе!")
    print(f"Режим работы: {ai_mode}")
    print("Используется режим POLLING - бот должен быть запущен постоянно")
    print("Для остановки нажмите Ctrl+C")
    print("=" * 50)
    
    try:
        # Запускаем polling
        await dp.start_polling(bot, drop_pending_updates=True)
    except KeyboardInterrupt:
        logger.info("Получен сигнал остановки (Ctrl+C)")
        raise
    finally:
        logger.info("Закрываем сессию бота...")
        await bot.session.close()
        logger.info("Бот полностью остановлен")


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
    except Exception as e:
        logger.error(f"Критическая ошибка: {e}", exc_info=True)
        sys.exit(1)
