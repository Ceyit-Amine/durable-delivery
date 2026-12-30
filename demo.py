import asyncio
from uuid import uuid4
from temporalio.client import Client
from temporalio.worker import Worker
from flow import Delivery, ship


async def recover():
    client = await Client.connect("127.0.0.1:7233")
    key = "delivery-" + uuid4().hex
    async with Worker(client, task_queue=key, workflows=[Delivery], activities=[ship]):
        handle = await client.start_workflow(Delivery.run, id=key, task_queue=key)
        attempts = await asyncio.wait_for(handle.result(), timeout=40)
    saved = await client.get_workflow_handle(key).result()
    return attempts, saved


if __name__ == "__main__":
    print("attempts, replayed result", asyncio.run(recover()))
