import asyncio

async def task1():
    print('task1 开始执行')
    await asyncio.sleep(5)
    print('task1 结束执行')
    return 10

async def main():
    print('main 开始执行')
    event_loop = asyncio.get_running_loop()
    future = event_loop.create_future()
    print(type(future))
    print(type(event_loop))
    t1 = event_loop.create_task(task1())
    print(type(t1))

asyncio.run(main())