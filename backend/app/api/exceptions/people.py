from .base import NotFoundError, AlreadyExistsError


class PersonNotFoundError(NotFoundError):
    code = "person_not_found"

    def __init__(self, person_type: str, person_id: int):
        super().__init__(
            f"{person_type} with id={person_id} not found",
            person_type=person_type,
            person_id=person_id,
        )


class PersonAlreadyExistsError(AlreadyExistsError):
    code = "person_already_exists"

    def __init__(self, person_type: str, username: str):
        super().__init__(
            f"{person_type} with username={username} already exists",
            person_type=person_type,
            username=username,
        )


class GroupNotFoundError(NotFoundError):
    code = "group_not_found"

    def __init__(self, group_id: str):
        super().__init__(f"Group with id={group_id} not found", group_id=group_id)
