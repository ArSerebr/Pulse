from openai import OpenAI
import os
import re
from dotenv import load_dotenv
from models import Prompt

load_dotenv()

class LLM:
    def __init__(self):
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY"),
            max_retries=0
        )

    def get_response(self, prompt: Prompt) -> str:
        response = self.client.chat.completions.create(
            model="deepseek/deepseek-r1-0528-qwen3-8b:free",
            messages=[
                {"role": "system", "content": self._get_system()},
                {"role": "user", "content": self._get_prompt_from_model(prompt)}
                ],
            response_format={"type": "text"}
        )
        raw_text = response.choices[0].message.content
        plain_text = self._strip_markdown(raw_text)
        return {"text": plain_text}

    @staticmethod
    def _get_prompt_from_model(model: Prompt) -> str:
        prompt = f"""
        Тикер компании: {model.ticker}
        Именование компании: {model.briefName}
        Тексты: {model.texts}
        """
        return prompt

    @staticmethod
    def _get_system() -> str:
        system_text = """Ты финансовый аналитик, задача которого проанализировать, что пользователи пишут в социальных сетях о финансовом инструменте.
        Используй только информацию из предоставленных ниже текстов.
        Не используй информацию из других источников.
        Следи, чтобы информация которую ты анализируешь, была только об этой компании (в тексте может быть инфа о других компаниях, но ты должен её игнорировать).
        Формат ответа должен быть по следующей структуре: Негативные факторы, положительные факторы, события которые ожидают инвесторы, потенциальное влияние этих событий. Общий настрой рынка.
        Самое важное - понять общий настрой рынка. Чего ждут инвесторы? Роста, падения, стабильности?
        Пытайся говорить более понятным языком, ты общаешься с частными инвесторами без образования.
        Отвечай обычным текстом без markdown: не используй заголовки, списки, подчёркивание, **жирный**, `код` и т.п. Разрешены только обычные переносы строк.
        Не более 4096 символов"""
        return system_text

    @staticmethod
    def _strip_markdown(text: str) -> str:
        # Удаляем бэктики и блоки кода
        text = re.sub(r"```[\s\S]*?```", "", text)
        text = text.replace("`", "")
        # Убираем заголовки и списки (начальные #, -, *, +, цифры.)
        text = re.sub(r"^\s{0,3}#{1,6}\s+", "", text, flags=re.MULTILINE)
        text = re.sub(r"^\s*[-*+]\s+", "", text, flags=re.MULTILINE)
        text = re.sub(r"^\s*\d+\.[)\s]+", "", text, flags=re.MULTILINE)
        # Убираем жирный/курсив/подчеркнутый
        text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
        text = re.sub(r"\*([^*]+)\*", r"\1", text)
        text = re.sub(r"__([^_]+)__", r"\1", text)
        text = re.sub(r"_([^_]+)_", r"\1", text)
        # Убираем ссылки вида [текст](url) -> текст
        text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", text)
        # Схлопываем лишние пустые строки
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()