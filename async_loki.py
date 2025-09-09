import logging
import asyncio
import threading
import aiohttp
import aioloki

class AsyncGrafanaLokiHandler(logging.Handler):
    def __init__(self):
        super().__init__()
        self.loop = asyncio.new_event_loop()
        self.thread = threading.Thread(target=self._start_loop, daemon=True)
        self.thread.start()

        self.session = None
        self.loki_handler = None

        # Schedule async init of aiohttp session and aioloki client
        asyncio.run_coroutine_threadsafe(
            self._async_init(), self.loop)

    def _start_loop(self):
        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()

    async def _async_init(self):
        self.session = aiohttp.ClientSession()
        self.loki_handler = aioloki.AioLokiHandler(
            "http://devdash.deepgrade.app:3100/api/prom/push",
            tags={"async_test": "Async_test_py"},
            session=self.session
        )

    def emit(self, record):
        if self.loki_handler:
            coro = self.loki_handler.emit(record)
            if coro is not None and asyncio.iscoroutine(coro):
                asyncio.run_coroutine_threadsafe(coro, self.loop)

    def close(self):
        async def _close():
            await self.session.close()

        # Clean up aiohttp session and stop event loop thread
        asyncio.run_coroutine_threadsafe(_close(), self.loop).result()
        self.loop.call_soon_threadsafe(self.loop.stop)
        self.thread.join()
        super().close()