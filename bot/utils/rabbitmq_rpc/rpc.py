import asyncio
import json
import uuid
from typing import Any
import pydantic

from faststream.rabbit import RabbitBroker, RabbitQueue
from pydantic import BaseModel


class RPCBroker(RabbitBroker):
    """
    Брокер для RPC-запросов (например, из бота) и получения ответа через временные очереди.
    """

    async def rpc(
        self,
        data: Any,
        queue_name: str,
        response_mode: pydantic.BaseModel = None,
        timeout: float = 10.0,
    ) -> Any:
        correlation_id = str(uuid.uuid4())
        reply_queue_name = f"{queue_name}__reply_{correlation_id}"
        reply_queue = RabbitQueue(
            reply_queue_name, auto_delete=True, exclusive=True
        )
        await self.declare_queue(reply_queue)
        connection = await self.connect()
        channel = await connection.channel()
        queue = await channel.get_queue(reply_queue_name)
        future = asyncio.get_event_loop().create_future()

        async def on_message(message):
            async with message.process(ignore_processed=True):
                if message.correlation_id == correlation_id:
                    body = message.body
                    if response_mode is not None:
                        body = response_mode(**json.loads(body.decode()))
                    elif isinstance(body, (bytes, bytearray)):
                        body = json.loads(body.decode())
                    if not future.done():
                        future.set_result(body)

        consumer_tag = await queue.consume(on_message)
        payload = {
            "data": data.model_dump() if isinstance(data, BaseModel) else data,
            "reply_to": reply_queue_name,
            "correlation_id": correlation_id,
        }
        await self.publish(
            json.dumps(payload),
            queue=queue_name,
            correlation_id=correlation_id,
        )
        try:
            return await asyncio.wait_for(future, timeout)
        finally:
            await queue.cancel(consumer_tag)
            await queue.delete(if_unused=False, if_empty=False)
