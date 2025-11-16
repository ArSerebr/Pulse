"""Sync Client for TCS PULSE api"""
from calendar import setfirstweekday
from typing import Dict, Optional

import asyncio
import httpx
from fake_useragent import UserAgent
from fake_useragent.errors import FakeUserAgentError

import logging
from . import settings


try:
    ua = UserAgent().random
except (IndexError, FakeUserAgentError):
    ua = settings.USER_AGENT


class AsyncClientBase:
    """Base class for API client"""

    def __init__(self, base_url: str):
        headers = {
            "Content-type": "application/json",
            "Accept": "application/json",
            "User-agent": ua,
        }

        logging.basicConfig(
        level=logging.DEBUG,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # Включение логгера httpx
        httpx_logger = logging.getLogger("httpx")
        httpx_logger.setLevel(logging.DEBUG)
        
        data = {"appName": "invest", "origin": "web", "platform": "web"}
        self._client = httpx.AsyncClient(base_url=base_url, headers=headers, params=data)
        #self._client = https.Client(base_url=base_url, headers=headers, params=data)

    async def __aenter__(self) -> "AsyncClientBase":
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.aclose()

    async def aclose(self):
        """Close network connections"""
        await self._client.aclose()

    async def _get(self, url, data, timeout=settings.TIMEOUT_SEC):
        """GET request to Dadata API"""
        response = await self._client.get(url, params=data, timeout=timeout)
        response.raise_for_status()
        return response.json()


class AsyncUserClient(AsyncClientBase):
    """User class for tpulse api"""

    BASE_URL = "https://www.tbank.ru/api/invest-gw/social/post/feed/v1"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    async def user_info(self, name: str) -> Optional[Dict]:
        """get user info by username"""
        url = "profile/nickname/%s" % name
        response = await self._get(url, data=None)
        return response["payload"] if response["status"] == "Ok" else None

    async def user_posts(self, user_id: str, cursor: int, **kwargs) -> Optional[Dict]:
        """get user posts by user id"""
        url = "profile/%s/post" % user_id
        data = {"limit": 30, "cursor": cursor}
        data.update(kwargs)
        response = await self._get(url, data)
        return response["payload"] if response["status"] == "Ok" else None


class AsyncPostClient(AsyncClientBase):
    """Ticker class for tpulse api"""

    BASE_URL = "https://www.tbank.ru/api/invest-gw/social/post/feed/v1"

    def __init__(self):
        super().__init__(base_url=self.BASE_URL)

    async def posts(self, ticker: str, cursor: int, **kwargs) -> Optional[Dict]:
        """get post info by ticker"""
        url = "post/instrument/%s" % ticker
        data = {"limit": 30, "cursor": cursor}
        data.update(kwargs)
        response = await self._get(url, data)
        # return response if response["status"] == "Ok" else None
        return response


class AsyncPulseClient:
    """Sync client for tpulse api"""

    def __init__(self):
        self._user = AsyncUserClient()
        self._post = AsyncPostClient()

    async def test(self):
        """test func"""
        pass

    async def get_user_info(self, name: str) -> Optional[Dict]:
        """Get user info"""
        return await self._user.user_info(name)

    async def get_posts_by_user_id(
        self, user_id: str, cursor: int = 999999999999999999, **kwargs
    ) -> Optional[Dict]:
        """Collect last 30 posts for user"""
        return await self._user.user_posts(user_id, cursor, **kwargs)

    async def get_posts_by_ticker(
        self, ticker: str, cursor: int = 999999999999999999, **kwargs
    ) -> Optional[Dict]:
        """Collect last 30 posts for ticker"""
        return await self._post.posts(ticker, cursor, **kwargs)

    async def __aenter__(self) -> "AsyncPulseClient":
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        await self.aclose()

    async def aclose(self):
        """Close network connections"""
        await self._user.aclose()
        await self._post.aclose()