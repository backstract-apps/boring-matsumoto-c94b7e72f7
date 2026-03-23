from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from agents import RunConfig, ModelSettings, InputGuardrail, OutputGuardrail
from agent_manager import (
    get_provider_client,
    MaysonAgentModelProvider,
    run_agent_query,
    AgentBaseDto,
    create_agent,
)
import asyncio
import threading
import time


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def post_agent_codeblock(
    request: Request, db: Session, system_prompt: str, user_prompt: str
):

    # Agent codeblock testing phase

    client = get_provider_client(api_provider="GEMINI", api_key="sdsscscxc")
    provider = MaysonAgentModelProvider(client)
    run_config = RunConfig(
        model="google/gemini-2.0-flash-exp",
        model_provider=provider,
        model_settings=ModelSettings(temperature=0.7),
    )

    codex_agent = create_agent(
        dto=AgentBaseDto(
            agent_name="codex",
            agent_description="",
            model_name="google/gemini-2.0-flash-exp",
            system_prompt=system_prompt,
            temperature=0.7,
            input_guardrails=[],
            output_guardrails=[],
            tools=[],
        )
    )
    result = await run_agent_query(codex_agent, user_prompt, run_config=run_config)
    return_var_name = result.final_output

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"agent_output": return_var_name},
    }
    return res


async def post_codeblock_testing(request: Request, db: Session):

    def _delayed_func():
        time.sleep(12121212)
        db = SessionLocal()
        try:
            pass
        finally:
            db.close()

    _thread = threading.Thread(target=_delayed_func, daemon=True)
    _thread.start()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res
