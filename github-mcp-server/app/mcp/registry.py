# Tool definitions & metadata
from app.mcp.schemas import (
    CreateRepoInput,
    CreateBranchInput,
    ListReposInput,
)

TOOLS = {
    "create_repository": {
        "description": "Create a new GitHub repository",
        "input_model": CreateRepoInput,
        "permissions": ["write"],
        "handler": "app.tools.create_repository",
    },
    "create_branch": {
        "description": "Create a branch from a base ref",
        "input_model": CreateBranchInput,
        "permissions": ["write"],
        "handler": "app.tools.create_branch",
    },
    "list_repositories": {
        "description": "List repositories for a user",
        "input_model": ListReposInput,
        "permissions": ["read"],
        "handler": "app.tools.list_repositories",
    },
}
