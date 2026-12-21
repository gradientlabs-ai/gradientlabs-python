from typing import List, Optional
from dataclasses import dataclass
from dataclasses_json import dataclass_json

from ._http_client import HttpClient
from ._pagination import ForwardPaginationInfo
from .file import File, FilePurpose


@dataclass_json
@dataclass(frozen=True)
class FileListParams:
    """FileListParams contains the parameters for listing files."""

    # cursor is the page to fetch, from `pagination.next` in a previous response.
    # Leave it out to get the first page.
    cursor: Optional[str] = None

    # purpose lists only the files with this purpose. Leave it out to list every file.
    purpose: Optional[FilePurpose] = None


@dataclass_json
@dataclass(frozen=True)
class FileListResponse:
    """FileListResponse is a page of files."""

    # files are your company's files on this page, newest first. A deleted file
    # isn't listed.
    files: List[File]

    # pagination contains the cursor for the next page, if there is one.
    pagination: ForwardPaginationInfo


def list_files(
    *, client: HttpClient, params: Optional[FileListParams] = None
) -> FileListResponse:
    """list_files returns a page of the files uploaded to your workspace, newest
    first. Without a purpose, test case files and agent media are both listed.

    Note: requires a `Management` API key."""
    query_params = {}
    if params is not None and params.cursor is not None:
        query_params["cursor"] = params.cursor
    if params is not None and params.purpose is not None:
        query_params["purpose"] = FilePurpose(params.purpose).value

    rsp = client.get(path="files", query_params=query_params)
    return FileListResponse.from_dict(rsp)
