"""
Platform integration foundation tests.
"""

from __future__ import annotations

import pytest

from app.agents import AgentGraph, LocalLLMClient, PromptTemplate, RetrievalPromptChain
from app.kafka import NoopEventPublisher, create_event_publisher
from app.mcp import MCPToolCall
from app.mcp.server import create_registry
from app.redis import InMemoryCache, create_cache
from app.vectorstores import InMemoryVectorStore, create_vector_store


@pytest.mark.asyncio
async def test_in_memory_cache():
    cache = InMemoryCache()

    await cache.set("key", {"value": 1})

    assert await cache.get("key") == {"value": 1}

    await cache.delete("key")

    assert await cache.get("key") is None


@pytest.mark.asyncio
async def test_cache_factory_uses_local_fallback():
    cache = create_cache()

    await cache.set("factory-key", {"value": 2})

    assert await cache.get("factory-key") == {"value": 2}


@pytest.mark.asyncio
async def test_in_memory_vector_store():
    store = InMemoryVectorStore()

    await store.upsert(id="1", vector=[1.0, 0.0], payload={"text": "hello"})
    await store.upsert(id="2", vector=[0.0, 1.0], payload={"text": "world"})

    results = await store.search(vector=[1.0, 0.0], limit=1)

    assert results[0].id == "1"


@pytest.mark.asyncio
async def test_vector_store_factory_uses_local_fallback():
    store = create_vector_store()

    await store.upsert(id="1", vector=[1.0, 0.0], payload={"chunk_id": 1})

    results = await store.search(vector=[1.0, 0.0], limit=1)

    assert results[0].payload["chunk_id"] == 1


@pytest.mark.asyncio
async def test_prompt_chain():
    chain = RetrievalPromptChain(
        PromptTemplate("Question: {question}\nContext: {context}"),
    )

    result = await chain.run(question="What?", context="Context")

    assert "Question: What?" in result


@pytest.mark.asyncio
async def test_prompt_chain_can_use_local_llm():
    chain = RetrievalPromptChain(
        PromptTemplate("Question: {question}\nContext: {context}"),
        LocalLLMClient(),
    )

    result = await chain.run(question="What?", context="Context")

    assert result.startswith("local-response:")


@pytest.mark.asyncio
async def test_agent_graph():
    graph = AgentGraph()

    async def node(state: dict[str, object]) -> dict[str, object]:
        return {"answer": state["question"]}

    graph.add_node(node)

    result = await graph.run({"question": "hello"})

    assert result["answer"] == "hello"
    assert graph.get_checkpoint(str(result["checkpoint_id"])) == result


@pytest.mark.asyncio
async def test_mcp_registry():
    registry = create_registry()

    result = await registry.call(
        MCPToolCall(
            name="health",
            arguments={},
        ),
    )

    assert result.result["status"] == "ok"


@pytest.mark.asyncio
async def test_mcp_registry_exposes_tool_definitions():
    registry = create_registry()

    definitions = registry.list_definitions()

    assert {definition.name for definition in definitions} == {"health", "time"}


@pytest.mark.asyncio
async def test_event_publisher_factory_uses_noop_by_default():
    publisher = create_event_publisher()

    assert isinstance(publisher, NoopEventPublisher)
    await publisher.publish(topic="test", key="1", payload={"ok": True})
