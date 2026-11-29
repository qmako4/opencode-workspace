# OpenCode Workspace

A personal cloud-based coding workspace using GitHub Codespaces and OpenCode. The development container installs OpenCode automatically and starts its protected web service when your Codespace starts.

## First launch

1. Open https://codespaces.new/qmako4/opencode-workspace and select the 2-core machine.
2. Wait for the development container's setup to finish.
3. Open the Terminal and run `opencode`. Select one of the free models for the initial test; free offers can change.
4. Ask it to build a small demo in a separate project folder, rather than editing the workspace configuration.

## Use from your phone

Open https://github.com/codespaces on your phone to start/resume the workspace. In the Codespace terminal, run `opencode pair` to get a one-time sign-in link. In the Ports panel, locate the private OpenCode port (49374); use its forwarded HTTPS address in place of `http://127.0.0.1:49374` in the sign-in link, keeping the remaining path unchanged. Open that link in your phone browser while signed into GitHub. It expires after five minutes and can be used only once. Do not share it.

Alternatively, OpenCode's official `opencode pair --remote` command establishes an encrypted, password-protected remote connection. This exposes the service to the internet, so only enable it deliberately and keep its password and pairing link private. Remote access is not enabled automatically by this repository.

## Working with other repositories

Use `gh repo clone OWNER/REPOSITORY projects/REPOSITORY` to clone a project you are authorized to access, then `cd projects/REPOSITORY` and run `opencode`. Your Codespace's default GitHub credentials may only have access to this repository; authenticate separately with narrowly scoped access for other private repositories if necessary. Use separate development branches and review changes before pushing them.

## Costs and safety

- GitHub Free personal accounts include 120 core-hours and 15 GB-month of Codespaces storage monthly (about 60 active hours on a 2-core machine).
- Stop the Codespace at https://github.com/codespaces when finished. Closing your browser does not stop it immediately. Check the GitHub billing dashboard and keep Codespaces spending capped at zero if you want to prevent overages.
- Start with free OpenCode models. Paid AI providers, image generation and extra compute are separate costs. Do not enable automatic credit top-ups without deciding on a budget.
- Keep all forwarded development ports private. Do not commit API keys, passwords, pairing links or private project files. This repository is public; consider making it private before adding any personal configuration.

Official references: https://opencode.ai/docs/cli/web/ and https://docs.github.com/en/codespaces.
