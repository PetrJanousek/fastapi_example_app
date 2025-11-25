import httpx
from typing import Dict, Any
from app.core.config import settings


class ShopifyClient:
    def __init__(self):
        self.api_key = settings.SHOPIFY_API_KEY
        self.base_url = "https://your-store.myshopify.com/admin/api/2023-10"

    async def get_products(self) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/products.json",
                headers={"X-Shopify-Access-Token": self.api_key},
            )
            return response.json()
