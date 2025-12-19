from openai import OpenAI
from models.llm_request import LLMRequest
from models.llm_response import LLMResponse
from config.settings import get_settings


class LLMClient:
    def __init__(self):
        self.settings = get_settings()
        self.client = OpenAI(api_key=self.settings.openai_api_key)
        self.model = self.settings.openai_model

    def execute(self, request: LLMRequest) -> LLMResponse:
        """Execute an LLM request and return the response."""
        messages = []
        
        if request.system_prompt:
            messages.append({
                "role": "system",
                "content": request.system_prompt
            })
        
        messages.append({
            "role": "user",
            "content": request.user_prompt
        })

        response = self.client.chat.completions.create(
            model=request.model or self.model,
            messages=messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )

        return LLMResponse(
            output=response.choices[0].message.content,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens
            }
        )

