from app.github.client import github_request

async def run(input: dict):
    ref = await github_request(
        "GET",
        f"/repos/{input['owner']}/{input['repo']}/git/ref/heads/{input['from_ref']}",
    )

    sha = ref["object"]["sha"]

    return await github_request(
        "POST",
        f"/repos/{input['owner']}/{input['repo']}/git/refs",
        json={
            "ref": f"refs/heads/{input['new_branch']}",
            "sha": sha,
        },
    )
