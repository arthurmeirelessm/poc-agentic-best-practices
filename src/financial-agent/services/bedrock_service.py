from __future__ import annotations

import json
import os
from pathlib import Path
from typing import TypeVar

from langchain_aws import ChatBedrockConverse
from pydantic import BaseModel


T = TypeVar("T", bound=BaseModel)


class BedrockService:
    """
    Ponto único de integração com Amazon Bedrock.

    Os nodes não criam clientes nem escolhem modelos diretamente.
    """

    def __init__(self) -> None:
        self.region_name = os.getenv("AWS_REGION", "us-east-1")
        self.model_id = os.getenv(
            "BEDROCK_MODEL_ID",
            "global.anthropic.claude-haiku-4-5-20251001-v1:0",
        )
        self.temperature = float(
            os.getenv("BEDROCK_TEMPERATURE", "0")
        )
        self.default_max_tokens = int(
            os.getenv("BEDROCK_MAX_TOKENS", "1200")
        )

        self._llm = ChatBedrockConverse(
            model_id=self.model_id,
            region_name=self.region_name,
            temperature=self.temperature,
            max_tokens=self.default_max_tokens,
        )

        self._prompts_dir = (
            Path(__file__).resolve().parent.parent / "prompts"
        )

    def invoke_text(
        self,
        prompt: str,
        max_tokens: int | None = None,
    ) -> str:
        llm = self._llm

        if max_tokens is not None:
            llm = llm.bind(max_tokens=max_tokens)

        response = llm.invoke(prompt)
        content = response.content

        if isinstance(content, str):
            return content.strip()

        # Alguns modelos podem devolver blocos estruturados.
        if isinstance(content, list):
            text_parts = []
            for block in content:
                if isinstance(block, dict) and "text" in block:
                    text_parts.append(str(block["text"]))
                else:
                    text_parts.append(str(block))
            return "\n".join(text_parts).strip()

        return str(content).strip()

    def invoke_structured(
        self,
        prompt: str,
        schema: type[T],
        max_tokens: int | None = None,
    ) -> T:
        llm = self._llm

        if max_tokens is not None:
            llm = llm.bind(max_tokens=max_tokens)

        structured_llm = llm.with_structured_output(schema)
        result = structured_llm.invoke(prompt)

        if isinstance(result, schema):
            return result

        return schema.model_validate(result)

    def load_prompt(self, filename: str) -> str:
        path = self._prompts_dir / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Prompt não encontrado: {path}"
            )

        return path.read_text(encoding="utf-8")

    @staticmethod
    def to_json(value: object) -> str:
        return json.dumps(
            value,
            ensure_ascii=False,
            indent=2,
            default=str,
        )


bedrock_service = BedrockService()
