from app.github.client import github_request

async def run(input: dict):
    return await github_request(
        "GET",
        f"/users/{input['owner']}/repos",
    )
