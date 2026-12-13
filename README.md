# Rymusix player configurations

This is a data-only branch of the single riynk/ry-musix repository. It is not a separate application or Gradle module.

- player_configs.json: player signature and function configuration consumed by the Android source.
- player-registry.json: metadata about known player versions.

The Android app reads the owned feed from this branch:
https://raw.githubusercontent.com/riynk/ry-musix/player-configs/player_configs.json

A CDN mirror serves the same branch:
https://cdn.jsdelivr.net/gh/riynk/ry-musix@player-configs/player_configs.json
