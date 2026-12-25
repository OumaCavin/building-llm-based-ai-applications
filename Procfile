# Process types for the platforms that read a Procfile.
#
# Railway and Heroku read this file. Every platform that runs a container
# uses scripts/entrypoint.sh instead, with the same environment variables.

web: bash scripts/entrypoint.sh
bot: python apps/whatsapp_bot.py
