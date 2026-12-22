import requests

from services.general.helpers.base_helper import BaseHelper


class UserHelper(BaseHelper):
    ENDPOINT_PREFIX = "/users"

    ME_ENDPOINT = f"{ENDPOINT_PREFIX}/me"

    def get_me(self, headers: dict | None = None) -> requests.Response:
        response = self.api_utils.get(self.ME_ENDPOINT, headers=headers)
        return response
