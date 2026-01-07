# read/write scope checks
def enforce_permission(tool_permissions: list[str], requested: str):
    if requested not in tool_permissions:
        raise PermissionError(f"Permission '{requested}' not allowed")
