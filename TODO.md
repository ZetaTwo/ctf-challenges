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
