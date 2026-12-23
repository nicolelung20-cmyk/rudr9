# RUDR9 + Ponytail: macOS-safe integration

This integration packages the supplied Ponytail injector alongside the existing RUDR9 repository without replacing the user's live Hermes configuration.

## Why this wrapper exists

The supplied `wire-and-launch.sh` is not safe for an existing customized Hermes installation: it replaces role `SOUL.md` files with `cat >`, attempts network skill installs across every profile, enables a plugin, and launches Hermes. The supplied RUDR9 installer also writes role SOUL files and changes profile tool permissions. Those operations can overwrite ANNE-specific instructions and authority settings.

This integration keeps the supplied role SOUL files as **reference-only** material and offers an additive plugin staging path.

## Install on macOS

From this directory:

```bash
bash ./install-additive.sh --dry-run
bash ./install-additive.sh
```

The default install copies only `plugin/rudr9-ponytail/{__init__.py,plugin.yaml}` into `~/.hermes/plugins/rudr9-ponytail`. It does not enable the plugin and does not edit `~/.hermes/config.yaml`, any profile config, any `SOUL.md`, Ollama models, LaunchAgents, or running services.

After reviewing the plugin, enable it explicitly:

```bash
hermes plugins enable rudr9-ponytail
hermes plugins list
```

To replace an existing plugin, inspect it first and use `--replace`; the installer creates a timestamped backup before replacement. `--enable` is an explicit opt-in that runs the Hermes enable command after staging.

## Context window is separate

The supplied `fix-ollama-64k.sh` has a Linux-only systemd path and a `--hermes-only` path that changes global model settings. Do not run either blindly on the existing Mac. Confirm the live Ollama model context first, then change only the intended Hermes context keys with a backup. This plugin installer deliberately does not alter model or context settings.

## Ponytail SOUL files

`reference-souls/` contains the eight supplied role files for review and manual comparison only. They are not copied into `~/.hermes` because replacing live role instructions could erase existing ANNE-specific rules.

## Validation

Run the standard-library test suite without installing dependencies:

```bash
python3 -m unittest discover -s tests -v
```

The tests validate intensity selection and the hook's return shape. They do not prove that a particular Hermes version loads or executes the plugin hook; verify that with `hermes plugins list` and a controlled smoke test after enabling.
