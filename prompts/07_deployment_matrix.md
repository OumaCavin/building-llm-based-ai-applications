# Prompt 07 — Build the deployment matrix

**Use it when:** the applications work locally and the work has to reach a
hosting platform.

## Placeholders

| Placeholder | Meaning |
|---|---|
| `{{CLOUD_PLATFORMS}}` | the platforms that need a configuration file |
| `{{RUNTIME}}` | the language and version |
| `{{APP_ENTRYPOINT}}` | the file the platform starts |
| `{{ENV_CONTRACT}}` | the environment variables the platforms read |

## The prompt

```text
Make {{PROJECT_NAME}} deployable, locally and on {{CLOUD_PLATFORMS}}.

THE CONTRACT
Every platform reads the same three environment variables, {{ENV_CONTRACT}},
and the same entry point. One container image, one start command, one
contract. A platform that needs something different gets a configuration
file that maps onto the contract, not a fork of the code.

LOCAL SET
- A plain runtime option that needs only {{RUNTIME}} and the requirements file.
- A container option: one image, one command.
- An option that starts every application at once.
- A script that starts the messaging bot and prints the public address it
  needs.
- A task runner that wraps the commands, so nothing can only be done through
  the task runner.

CLOUD SET, ONE FILE PER PLATFORM
- The configuration file each platform expects, written to that platform's
  own schema: a blueprint, a manifest, an infrastructure file, a container
  definition.
- A guide per platform: what to create first, the build command, the deploy
  command, the secrets to set, what it costs, and how to roll it back.
- The local set and the cloud set in one table, so a reader can see the
  whole menu.

RULES
- A platform without a configuration file is not deployed, it is described.
  Write the file.
- No secret is ever written into a file. The platform reads them from the
  environment, and the documentation says where to set them.
- The application must come up with no credential set, on the offline
  engine. A deployment that needs a key to start is not finished.
- Write a checker that asserts every configuration file exists and parses.
  A configuration that does not parse fails at the worst moment, which is
  usually a deploy.

OUTPUT
- The table of options, local and cloud.
- The list of configuration files, one line each on what it does.
Then check them all with the checker and report what you actually saw.
```

## After running it

- [ ] Every platform in the list has a configuration file that parses.
- [ ] The local options were actually started, not only described.
- [ ] No secret appears in any file or in any command output.
