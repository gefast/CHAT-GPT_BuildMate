# BuildMate 0.4.5 development build

The `buildmate-0.4.5` branch is built from the reviewed 0.4.4 branch. The workflow verifies the 0.4.3 base archive, applies the checked 0.4.4 migration and the 0.4.5 patch, validates metadata and resources, and builds with Java 25 and Gradle 9.9.0.

The stable `main` branch is intentionally not changed by this development build.

The multiplayer permission check uses Minecraft 26.4 `SuggestionBox.verifyCommand` and the server-provided suggestion context; unavailable or restricted commands are rejected before anything is sent.
