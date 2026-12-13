# Rymusix

Rymusix is an Android music-player project maintained by **riynk**.

This repository contains the Android source adapted from an existing open-source music-player codebase. This release branch uses the Rymusix application identity, package namespace, internal resources, branch references, and repository URLs. The main branch remains the primary development branch. Original license terms and upstream notices remain in [LICENSE](LICENSE) and [NOTICE](NOTICE).

## Repository

- Main source: https://github.com/riynk/ry-musix
- Maintainer: https://github.com/riynk
- Player configuration data: the player-configs branch
- Translation work: the weblate-rymusix-app branch (translation service is not connected yet)
- Release source: GitHub Releases for this repository

## Current availability

- Android source code: available in this repository.
- APK downloads and public releases: **Belum tersedia**.
- Public website: **Belum tersedia**.
- Hosted update service: **Belum tersedia**; the updater is pointed at this repository's Releases API and becomes useful after a Rymusix release is published.
- Community/support channel: **Belum tersedia**.
- Translation portal: **Belum tersedia**.
- Discord application/OAuth identity: **Belum tersedia**; Discord login is disabled until a Rymusix application is configured.
- Public player-config feed: available from the player-configs branch in this repository.

## Build

Requirements: JDK 21 and Android SDK as required by the Gradle Android plugin.

Build the FOSS debug variant with:

    ./gradlew :app:assembleFossDebug

The application source is organized into Gradle modules. Build from one branch at a time; Git branches are alternative source snapshots, not modules that are automatically combined into one APK.

## Branches

- main: primary Android source.
- weblate-rymusix-app: source snapshot reserved for translation changes.
- release/9.17.0: older release-source snapshot, retained for reference.
- player-configs: data-only player configuration and registry files; it is not an Android Gradle module.

## Upstream and license

This project retains the upstream attribution and notices required by the original source and its dependencies. See [NOTICE](NOTICE) and [LICENSE](LICENSE). Changes made for Rymusix do not remove the rights or notices of upstream authors.
