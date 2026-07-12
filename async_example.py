import asyncio

async def get_cards():
    await asyncio.sleep(5)
    return ["card1", "card2"]


async def main():
    cards = await get_cards()
    print(cards)


asyncio.run(main())