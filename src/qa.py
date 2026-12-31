import json
import logging
import time
import uuid
from logging.handlers import RotatingFileHandler

from pydantic_ai.messages import ToolCallPart

from agent import agent

log = logging.getLogger("cat_agent")
log.setLevel(logging.INFO)
log.propagate = False
_handler = RotatingFileHandler("cat_agent.log", maxBytes=1_000_000, backupCount=3, encoding="utf-8")
_handler.setFormatter(logging.Formatter("%(message)s"))
log.addHandler(_handler)


def ask(question: str) -> dict:
    """ Ask the cat agent a question and log what happened in cat_agent.log, one JSON object per line. """

    record = {"id": uuid.uuid4().hex[:8], "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "question": question}
    start = time.perf_counter()
    try:
        result = agent.run_sync(question)
        usage = getattr(result, 'usage', None)
        record.update(
            answer=str(result.output),
            tools=[p.tool_name for m in result.all_messages() for p in m.parts if isinstance(p, ToolCallPart)],
            requests=getattr(usage, 'requests', None),
            input_tokens=getattr(usage, 'input_tokens', None),
            output_tokens=getattr(usage, 'output_tokens', None)
        )
        return record
    except Exception as exc:
        record["error"] = f"{type(exc).__name__}: {exc}"
        raise
    finally:
        record["seconds"] = round(time.perf_counter() - start, 2)
        log.info(json.dumps(record, ensure_ascii=False))