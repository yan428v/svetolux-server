from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import Category, Product

CATEGORIES: list[str] = ["LED", "Накаливания", "Галогенные"]


def _products_payload(category_ids: dict[str, int]) -> list[dict[str, object]]:
    led: int = category_ids["LED"]
    incandescent: int = category_ids["Накаливания"]
    halogen: int = category_ids["Галогенные"]
    return [
        {
            "name": "LED лампа A60 10W E27",
            "description": "Светодиодная лампа общего назначения, тёплый свет.",
            "price": Decimal("89.90"),
            "image_url": "/images/led-a60-10w.jpg",
            "category_id": led,
            "power_watts": 10,
            "base_type": "E27",
            "color_temp": 2700,
            "stock": 150,
        },
        {
            "name": "LED лампа A60 12W E27",
            "description": "Светодиодная лампа повышенной яркости.",
            "price": Decimal("109.90"),
            "image_url": "/images/led-a60-12w.jpg",
            "category_id": led,
            "power_watts": 12,
            "base_type": "E27",
            "color_temp": 4000,
            "stock": 120,
        },
        {
            "name": "LED лампа G45 7W E14",
            "description": "Светодиодная лампа-шар для бра и люстр.",
            "price": Decimal("75.50"),
            "image_url": "/images/led-g45-7w.jpg",
            "category_id": led,
            "power_watts": 7,
            "base_type": "E14",
            "color_temp": 3000,
            "stock": 200,
        },
        {
            "name": "LED лампа GU10 5W",
            "description": "Точечная светодиодная лампа для встраиваемых светильников.",
            "price": Decimal("129.00"),
            "image_url": "/images/led-gu10-5w.jpg",
            "category_id": led,
            "power_watts": 5,
            "base_type": "GU10",
            "color_temp": 4000,
            "stock": 180,
        },
        {
            "name": "LED лампа C37 свеча 6W E14",
            "description": "Светодиодная лампа в форме свечи.",
            "price": Decimal("82.00"),
            "image_url": "/images/led-c37-6w.jpg",
            "category_id": led,
            "power_watts": 6,
            "base_type": "E14",
            "color_temp": 2700,
            "stock": 160,
        },
        {
            "name": "LED лампа A65 15W E27",
            "description": "Мощная светодиодная лампа для больших помещений.",
            "price": Decimal("159.00"),
            "image_url": "/images/led-a65-15w.jpg",
            "category_id": led,
            "power_watts": 15,
            "base_type": "E27",
            "color_temp": 6500,
            "stock": 90,
        },
        {
            "name": "LED лампа R63 8W E27",
            "description": "Зеркальная светодиодная лампа направленного света.",
            "price": Decimal("139.00"),
            "image_url": "/images/led-r63-8w.jpg",
            "category_id": led,
            "power_watts": 8,
            "base_type": "E27",
            "color_temp": 4000,
            "stock": 70,
        },
        {
            "name": "LED филаментная A60 8W E27",
            "description": "Декоративная филаментная лампа в стиле ретро.",
            "price": Decimal("199.00"),
            "image_url": "/images/led-filament-a60.jpg",
            "category_id": led,
            "power_watts": 8,
            "base_type": "E27",
            "color_temp": 2700,
            "stock": 60,
        },
        {
            "name": "Лампа накаливания A55 60W E27",
            "description": "Стандартная лампа накаливания общего назначения.",
            "price": Decimal("29.90"),
            "image_url": "/images/inc-a55-60w.jpg",
            "category_id": incandescent,
            "power_watts": 60,
            "base_type": "E27",
            "color_temp": 2700,
            "stock": 300,
        },
        {
            "name": "Лампа накаливания A55 100W E27",
            "description": "Лампа накаливания повышенной мощности.",
            "price": Decimal("34.90"),
            "image_url": "/images/inc-a55-100w.jpg",
            "category_id": incandescent,
            "power_watts": 100,
            "base_type": "E27",
            "color_temp": 2700,
            "stock": 220,
        },
        {
            "name": "Лампа накаливания свеча 40W E14",
            "description": "Лампа накаливания в форме свечи для люстр.",
            "price": Decimal("32.00"),
            "image_url": "/images/inc-c37-40w.jpg",
            "category_id": incandescent,
            "power_watts": 40,
            "base_type": "E14",
            "color_temp": 2700,
            "stock": 180,
        },
        {
            "name": "Лампа накаливания шар G45 25W E14",
            "description": "Декоративная лампа накаливания.",
            "price": Decimal("28.50"),
            "image_url": "/images/inc-g45-25w.jpg",
            "category_id": incandescent,
            "power_watts": 25,
            "base_type": "E14",
            "color_temp": 2700,
            "stock": 140,
        },
        {
            "name": "Лампа накаливания зеркальная R63 60W E27",
            "description": "Лампа направленного света с зеркальным отражателем.",
            "price": Decimal("69.00"),
            "image_url": "/images/inc-r63-60w.jpg",
            "category_id": incandescent,
            "power_watts": 60,
            "base_type": "E27",
            "color_temp": 2700,
            "stock": 80,
        },
        {
            "name": "Лампа накаливания A55 75W E27",
            "description": "Лампа накаливания средней мощности.",
            "price": Decimal("31.50"),
            "image_url": "/images/inc-a55-75w.jpg",
            "category_id": incandescent,
            "power_watts": 75,
            "base_type": "E27",
            "color_temp": 2700,
            "stock": 250,
        },
        {
            "name": "Галогенная лампа JCDR 35W GU5.3",
            "description": "Галогенная точечная лампа с отражателем.",
            "price": Decimal("119.00"),
            "image_url": "/images/halo-jcdr-35w.jpg",
            "category_id": halogen,
            "power_watts": 35,
            "base_type": "GU5.3",
            "color_temp": 3000,
            "stock": 110,
        },
        {
            "name": "Галогенная лампа JCDR 50W GU10",
            "description": "Галогенная точечная лампа с цоколем GU10.",
            "price": Decimal("139.00"),
            "image_url": "/images/halo-jcdr-50w-gu10.jpg",
            "category_id": halogen,
            "power_watts": 50,
            "base_type": "GU10",
            "color_temp": 3000,
            "stock": 95,
        },
        {
            "name": "Галогенная лампа A55 42W E27",
            "description": "Галогенная лампа эконом-класса вместо накаливания.",
            "price": Decimal("89.00"),
            "image_url": "/images/halo-a55-42w.jpg",
            "category_id": halogen,
            "power_watts": 42,
            "base_type": "E27",
            "color_temp": 2900,
            "stock": 130,
        },
        {
            "name": "Галогенная лампа G9 40W",
            "description": "Капсульная галогенная лампа G9.",
            "price": Decimal("99.00"),
            "image_url": "/images/halo-g9-40w.jpg",
            "category_id": halogen,
            "power_watts": 40,
            "base_type": "G9",
            "color_temp": 3000,
            "stock": 75,
        },
        {
            "name": "Галогенная лампа JC 20W G4",
            "description": "Капсульная галогенная лампа G4 для подсветки.",
            "price": Decimal("69.00"),
            "image_url": "/images/halo-g4-20w.jpg",
            "category_id": halogen,
            "power_watts": 20,
            "base_type": "G4",
            "color_temp": 3000,
            "stock": 200,
        },
        {
            "name": "Галогенная лампа JCDR 75W GU5.3",
            "description": "Мощная галогенная точечная лампа.",
            "price": Decimal("149.00"),
            "image_url": "/images/halo-jcdr-75w.jpg",
            "category_id": halogen,
            "power_watts": 75,
            "base_type": "GU5.3",
            "color_temp": 3000,
            "stock": 60,
        },
    ]


async def seed_initial_data(session: AsyncSession) -> None:
    count: int = (
        await session.execute(select(func.count()).select_from(Category))
    ).scalar_one()
    if count > 0:
        return

    categories: dict[str, Category] = {name: Category(name=name) for name in CATEGORIES}
    session.add_all(categories.values())
    await session.flush()

    category_ids: dict[str, int] = {name: cat.id for name, cat in categories.items()}
    products: list[Product] = [Product(**payload) for payload in _products_payload(category_ids)]
    session.add_all(products)
    await session.commit()
