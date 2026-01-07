from app.github.client import github_request

async def run(input: dict):
    return await github_request(
        "POST",
        "/user/repos",
        json={
            "name": input["name"],
            "private": input.get("private", False),
        },
    )
