
import os
from dotenv import load_dotenv

load_dotenv()


def get_slack_bot_token(team_id: str) -> str:
    """
    Retrieve the Slack bot token associated with a Team ID.

    Team IDs and their corresponding bot tokens are loaded
    from environment variables.

    Args:
        team_id: Slack workspace Team ID.

    Returns:
        The corresponding Slack bot token.

    Raises:
        ValueError: If the Team ID is missing or not configured.
    """

    if not team_id:
        raise ValueError("Slack Team ID is required.")

    team_token_mapping = {
        os.getenv("SLACK_TEAM_ID_PRODUCTION"):
            os.getenv("SLACK_BOT_TOKEN_PRODUCTION"),

        os.getenv("SLACK_TEAM_ID_DEMO"):
            os.getenv("SLACK_BOT_TOKEN_DEMO")
    }

    # Exclude unconfigured environment-variable entries.
    team_token_mapping = {
        configured_team_id: token
        for configured_team_id, token in team_token_mapping.items()
        if configured_team_id and token
    }

    bot_token = team_token_mapping.get(team_id)

    if not bot_token:
        raise ValueError(
            f"No Slack bot token configured for Team ID: {team_id}"
        )

    return bot_token
