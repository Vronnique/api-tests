import requests

from services.general.helpers.base_helper import BaseHelper


class GradeHelper(BaseHelper):
    ENDPOINT_PREFIX = "/grades"

    ROOT_ENDPOINT = f"{ENDPOINT_PREFIX}/"
    STATS_ENDPOINT = f"{ENDPOINT_PREFIX}/stats"

    def post_grade(self, data: dict) -> requests.Response:
        response = self.api_utils.post(self.ROOT_ENDPOINT, data=data)
        return response

    def get_stats(
        self,
        student_id: int | None = None,
        teacher_id: int | None = None,
        group_id: int | None = None,
    ) -> requests.Response:
        params = {
            k: v
            for k, v in {
                "student_id": student_id,
                "teacher_id": teacher_id,
                "group_id": group_id,
            }.items()
            if v is not None
        }
        response = self.api_utils.get(self.STATS_ENDPOINT, params=params)
        return response
