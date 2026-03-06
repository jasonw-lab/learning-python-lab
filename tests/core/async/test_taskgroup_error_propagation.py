# Learning focus: TaskGroup failure propagation semantics
import asyncio
import pytest


async def ok() -> int:
    await asyncio.sleep(0)
    return 1


async def fail() -> int:
    await asyncio.sleep(0)
    raise RuntimeError("boom")


async def run_group() -> None:
    async with asyncio.TaskGroup() as tg:
        tg.create_task(ok())
        tg.create_task(fail())


def test_taskgroup_raises_exception_group():
    with pytest.raises(ExceptionGroup) as exc_info:
        asyncio.run(run_group())
    assert any(isinstance(e, RuntimeError) for e in exc_info.value.exceptions)
