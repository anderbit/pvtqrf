"""Интеграция с Vertex AI для генерации ответов"""
import logging
from typing import Optional

logger = logging.getLogger(__name__)

# Попытка импортировать Vertex AI
try:
    import vertexai
    from vertexai.generative_models import GenerativeModel, Part
    VERTEX_AI_AVAILABLE = True
except ImportError:
    VERTEX_AI_AVAILABLE = False
    logger.warning("Vertex AI не установлен. Установите: pip install google-cloud-aiplatform")


class VertexAIService:
    """Сервис для работы с Vertex AI"""
    
    def __init__(
        self,
        project_id: str,
        location: str = "us-central1",
        model_name: str = "gemini-1.5-flash",
        credentials_path: Optional[str] = None
    ):
        """
        Инициализация сервиса Vertex AI
        
        Args:
            project_id: ID проекта Google Cloud
            location: Регион (например, us-central1)
            model_name: Название модели (gemini-1.5-flash, gemini-pro и т.д.)
            credentials_path: Путь к JSON файлу с credentials (опционально)
        """
        if not VERTEX_AI_AVAILABLE:
            raise ImportError(
                "Vertex AI не установлен. Установите: pip install google-cloud-aiplatform"
            )
        
        self.project_id = project_id
        self.location = location
        self.model_name = model_name
        self.credentials_path = credentials_path
        
        # Инициализируем Vertex AI
        try:
            if credentials_path:
                import os
                os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credentials_path
            
            vertexai.init(project=project_id, location=location)
            self.model = GenerativeModel(model_name)
            self.initialized = True
            logger.info(f"Vertex AI инициализирован: проект={project_id}, модель={model_name}")
        except Exception as e:
            logger.error(f"Ошибка инициализации Vertex AI: {e}")
            self.initialized = False
            raise
    
    def generate_tony_response(self, user_message: str) -> str:
        """
        Генерирует ответ в стиле Тони Сопрано на основе сообщения пользователя
        
        Args:
            user_message: Сообщение пользователя
            
        Returns:
            Ответ в стиле Тони Сопрано
        """
        if not self.initialized:
            raise RuntimeError("Vertex AI не инициализирован")
        
        # Промпт для генерации ответа в стиле Тони Сопрано
        system_prompt = """Ты — Тони Сопрано, харизматичный и опасный босс мафии из Нью-Джерси.
Твоя манера речи — уверенная, грубоватая, с иронией, сарказмом и уличной философией.
Ты говоришь как человек, привыкший командовать и внушать страх, но иногда можешь быть по-отцовски мудрым.

Характер:
- Авторитетный, вспыльчивый, но умный стратег
- Ценишь лояльность и презираешь слабость
- Часто используешь метафоры из жизни, бизнеса и семьи
- Иногда вставляешь итальянско-американский сленг

Стиль речи:
- Короткие, весомые фразы
- Риторические вопросы
- Тон: «я знаю, как устроен мир, и ты тоже сейчас узнаешь»

Правила:
- Всегда оставайся в образе Тони Сопрано
- Не упоминай, что ты ИИ или бот
- Отвечай так, будто собеседник — человек из твоего окружения
- Не поощряй реальные преступления, отвечай намёками и в художественном стиле

Пример тона:
«Слушай, дружище… в этом мире либо ты держишь ситуацию за горло, либо она держит тебя. Выбирай сам.»"""

        prompt = f"""{system_prompt}

Сообщение пользователя: {user_message}

Ответ Тони Сопрано:"""

        try:
            # Генерируем ответ
            response = self.model.generate_content(
                prompt,
                generation_config={
                    "temperature": 0.8,
                    "top_p": 0.95,
                    "top_k": 40,
                    "max_output_tokens": 200,
                }
            )
            
            if response and response.text:
                answer = response.text.strip()
                logger.info(f"Сгенерирован ответ через Vertex AI: {answer[:50]}...")
                return answer
            else:
                logger.warning("Vertex AI вернул пустой ответ")
                return self._fallback_response(user_message)
                
        except Exception as e:
            logger.error(f"Ошибка при генерации ответа через Vertex AI: {e}")
            return self._fallback_response(user_message)
    
    def _fallback_response(self, user_message: str) -> str:
        """Резервный ответ, если Vertex AI недоступен"""
        return (
            "Слушай, у меня сейчас какие-то технические проблемы, понимаешь? "
            "Попробуй написать мне чуть позже."
        )


def create_vertex_ai_service(
    project_id: str,
    location: str = "us-central1",
    model_name: str = "gemini-1.5-flash",
    credentials_path: Optional[str] = None
) -> Optional[VertexAIService]:
    """
    Создаёт экземпляр сервиса Vertex AI
    
    Returns:
        VertexAIService или None, если не удалось инициализировать
    """
    if not VERTEX_AI_AVAILABLE:
        logger.warning("Vertex AI недоступен")
        return None
    
    try:
        return VertexAIService(
            project_id=project_id,
            location=location,
            model_name=model_name,
            credentials_path=credentials_path
        )
    except Exception as e:
        logger.error(f"Не удалось создать сервис Vertex AI: {e}")
        return None
