
# WhatsApp deployment notes

The bot in `apps/whatsapp_bot.py` receives messages on a webhook and
answers with the digital twin. This note records the platform choice and
every step needed to take it live.

## Platform choice

**Railway**, because it has a free tier, deploys straight from GitHub and
gives a public HTTPS address without a card. Heroku works the same way and
costs seven dollars a month; a plain server works as well if you already
have one.

| Platform | Cost | Setup |
| --- | --- | --- |
| Railway | Free tier, then usage based | Connect the repository, add variables, deploy |
| Heroku | Seven dollars a month | `Procfile`, `requirements.txt`, `git push heroku main` |
| Own server | Server cost only | systemd unit plus nginx in front |

## Files

```
apps/whatsapp_bot.py     the bot and its webhook
deploy/.env.example      the template for local secrets
deploy/Procfile          how the platform starts the bot
```

## Steps

1. Create a Twilio account and get the WhatsApp sandbox number.
2. Join the sandbox from your own phone by sending the join code.
3. Create a `.env` file next to the bot, from `deploy/.env.example`, and
   fill in the three Twilio values. Never commit it.
4. Install the dependencies:

   ```bash
   pip install flask twilio python-dotenv
   ```

5. Run the bot locally:

   ```bash
   python apps/whatsapp_bot.py
   ```

6. Expose it with a tunnel, because Twilio needs a public address:

   ```bash
   ngrok http 5000
   ```

   Copy the forwarding address, for example
   `https://abc123.ngrok.io/webhook`.

7. In the Twilio console, set **When a message comes in** to that address
   and save. The sandbox applies the change straight away.

8. Send a message to the sandbox number and check the reply.

9. Move to the platform: push the code, add the same three Twilio values
   as environment variables, and set the webhook to the deployed address.

## Security

* The credentials live in the environment, never in the code.
* The account SID and the auth token are never printed, not even masked.
* The webhook answers with text only, so a message cannot make the bot run
  code.
* Rate limiting caps each phone number at ten messages a minute, which keeps
  the bill predictable and the bot responsive.

## Monitoring

The bot exposes `GET /health`, which returns the number of open sessions.
Point a free uptime monitor at it. The Twilio console keeps the message log,
and the platform keeps the application log, so a failed webhook is visible
without any extra tooling.

## Rollback

The platform redeploys the last good commit. Push a fix, watch the deploy
log, and roll back from the platform dashboard if the new build misbehaves.
