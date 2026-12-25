
from slack_auth.slack_token_mapper import get_slack_bot_token


async def download_slack_file(
    session,
    private_download_url: str,
    temp_file_path: str,
    team_id: str
):
    """
    Download a Slack file using the bot token associated
    with the supplied Slack workspace Team ID.
    """

    if not team_id:
        raise ValueError(
            "team_id is required."
        )

    if not private_download_url:
        raise ValueError(
            "private_download_url is required."
        )

    if not temp_file_path:
        raise ValueError(
            "temp_file_path is required."
        )

    # Retrieve the appropriate workspace bot token.
    bot_token = get_slack_bot_token(team_id)

    headers = {
        "Authorization": f"Bearer {bot_token}"
    }

    async with session.get(
        private_download_url,
        headers=headers
    ) as response:

        if response.status != 200:
            raise Exception(
                f"Slack file download failed with status code {response.status}"
            )

        with open(temp_file_path, "wb") as file:
            file.write(await response.read())

    return temp_file_path
