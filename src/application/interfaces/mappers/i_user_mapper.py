from typing import Protocol, TypeVar

from ....domain.entities.base import UserBase


UserDTO = TypeVar("UserDTO")
UserEntity = TypeVar("UserEntity", bound=UserBase)


class UserMapper(Protocol[UserDTO, UserEntity]):
    def from_dto_to_entity(self, user_dto: UserDTO) -> UserEntity:
        pass
