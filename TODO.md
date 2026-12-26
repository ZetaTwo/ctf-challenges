* Double check imported events
* Clean up history
* Clean up binaries where applicable
* Write history and context
* Check for more events to include
* Create build and test system
* Make it easy to get the handout and run the service for a single challenge
  * Add a `handout` function to the Dagger module (`ci/`) that exports the player files for one challenge (`export-handouts` only does all of them at once)
  * Add a `service` function that starts one challenge, including sidecars, on a local port
  * Document both in the "Building and testing" section of the README
* Go through every challenge and validate it manually
  * The handout contains exactly what players should get: nothing missing, no flag, solution or non-public source
  * The service starts and works when run locally (where there is one)
* Re-enable automatic CI runs once the CI setup is done (currently manual only)
  * Only check challenges changed since the last good run on `main`, not the whole archive
  * Only check the README index for docs-only changes
  * For changes to the CI code itself, check a small representative sample of challenges
  * Keep the full run as a manual option
