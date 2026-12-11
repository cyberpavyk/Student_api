from .base import NotFoundError, AlreadyExistsError


class ObjectNotFoundError(NotFoundError):
    code = "object_not_found"

    def __init__(self, obj_type: str, obj_id: int):
        super().__init__(
            f"{obj_type} with id={obj_id} not found",
            obj_type=obj_type,
            obj_id=obj_id,
        )


class ObjectAlreadyExists(AlreadyExistsError):
    code = "object_already_exists"

    def __init__(self, obj_type: str, name: str):
        super().__init__(
            f"{obj_type} with name={name} already exists",
            obj_type=obj_type,
            name=name,
        )
