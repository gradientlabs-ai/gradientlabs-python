from typing import Dict, List
from enum import Enum
from datetime import datetime
from dataclasses import dataclass, field
from dataclasses_json import dataclass_json

from ._datetime import datetime_config


class FilePurpose(str, Enum):
    """FilePurpose is what a file is for."""

    # TEST_CASE files can be attached to a back-office test case.
    TEST_CASE: str = "test_case"

    # AGENT_MEDIA files are images with a title and a description.
    AGENT_MEDIA: str = "agent_media"


@dataclass_json
@dataclass(frozen=True)
class FileUpload:
    """FileUpload tells you where to send a file's contents."""

    # upload_id identifies the upload. Pass it to create_file once the file has
    # been uploaded.
    upload_id: str

    # upload_url is where to send the file, as an HTTP `PUT` with every header in headers.
    upload_url: str

    # content_type is the `Content-Type` header the `PUT` must send.
    content_type: str

    # headers are every header the `PUT` must send, `Content-Type` included.
    headers: Dict[str, str]

    # expires_at is when upload_url stops accepting the file.
    expires_at: datetime = field(metadata=datetime_config)

    # max_bytes is the largest file that can be uploaded, in bytes.
    max_bytes: int


@dataclass_json
@dataclass(frozen=True)
class File:
    """File is a file your company has uploaded."""

    # id is the file's unique identifier.
    id: str

    # ref is the file's name in a back-office test case, which lists it as `file_ref`.
    # It never changes.
    ref: str

    # file_name is the name the file was uploaded with, which the AI agent sees.
    file_name: str

    # content_type is the file's type, read from its contents. A HEIC or HEIF image is
    # stored as JPEG, so it shows `image/jpeg`.
    content_type: str

    # size_bytes is the file's size in bytes.
    size_bytes: int

    # created is when the file was uploaded.
    created: datetime = field(metadata=datetime_config)

    # purposes are what the file is for.
    purposes: List[FilePurpose] = field(default_factory=list)

    # title is a short name for the file, at most 100 characters. Agent media always
    # has one.
    title: str = ""

    # description is what the file shows, at most 500 characters. Agent media always
    # has one.
    description: str = ""
