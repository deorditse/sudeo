"""Lifecycle of explicitly composed background jobs; no transport knowledge."""

import asyncio
import logging
from contextlib import asynccontextmanager
from typing import Protocol


class BackgroundJob(Protocol):
    def execute(self) -> bool: ...


def application_lifespan(worker: BackgroundJob | None):
    @asynccontextmanager
    async def lifespan(app):
        stop = asyncio.Event()

        async def run_worker():
            while not stop.is_set():
                try:
                    progressed = await asyncio.to_thread(worker.execute)
                except Exception:
                    logging.getLogger("sudeo.backend").warning("background_job_unavailable")
                    progressed = False
                if not progressed:
                    try:
                        await asyncio.wait_for(stop.wait(), timeout=0.25)
                    except TimeoutError:
                        pass

        task = asyncio.create_task(run_worker()) if worker is not None else None
        try:
            yield
        finally:
            stop.set()
            if task is not None:
                await task

    return lifespan
