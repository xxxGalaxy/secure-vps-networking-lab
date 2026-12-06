# WeatherKit v3.3.2 logging privacy review

The iRingo Loon plugin can write configured weather-provider tokens and queried locations to script logs at verbose settings. The official release defaults to WARN. Four offline controls on the original request and response bundles found no request URL or sample location in captured output at explicit WARN or OFF. This corrected an initial inference that looked only at the order of statements inside the handlers. The bundled dependency applies the Loon argument earlier, during module initialization.

**Provenance.** The repository owner selected the project and supplied the version metadata displayed on their device. OpenAI Codex assisted with source inspection, drafting patches, and executing the offline checks. The Loon plugin date matched the official manifest. The release bundles used for testing came from GitHub and were hash-verified. Device cache bytes and real device logs were outside the verification scope.

## Findings and evidence

| Setting | Evidence | Conclusion |
|---|---|---|
| WARN and OFF | Four fresh simulated Loon environments ran the pinned release bundles with explicit levels, empty persistent storage and no network interface. Both request and response fixtures completed. | The tested startup paths suppressed the URL and sample location. |
| INFO | Static inspection of the published bundles and source showed a configuration dump and full request URL logging. | A configured provider token or coordinates in a query path can reach the script log. Exposure depends on the data present and access to those logs. |
| DEBUG and ALL | The bundled utility logs normalized script arguments and merged configuration values. | Remediation needs to cover both the application and its dependency. |

[Release and source commit](https://github.com/NSRingo/WeatherKit/releases/tag/v3.3.2) · [WeatherKit configuration logging](https://github.com/NSRingo/WeatherKit/blob/c40e8f8a13c8304a7ef500cb74acc5948af14b3f/src/function/setENV.mjs) · [Utility initialization](https://unpkg.com/@nsnanocat/util@2.7.4/lib/argument.mjs) · [Utility configuration merge](https://unpkg.com/@nsnanocat/util@2.7.4/getStorage.mjs)

## Verification record

| Evidence | Result |
|---|---|
| [Original bundle controls](release-controls.mjs) and [output](release-tests.txt) | 4 passed. The runner checks both official bundle hashes before execution. |
| [Application patch and regression tests](weatherkit-v3.3.2.patch), [utility patch](util-2.7.4.patch) and [output](privacy-tests.txt) | 6 passed, one process per log level. The patched helpers retained a synthetic token and parsed both location formats correctly. Captured logs contained none of the test values. |
| [Existing project test output](upstream-tests.txt) | 13 passed across Worker routing and rewrite-module tests. |

The two patches are local candidates. The full build required a locked GitHub Packages dependency that returned HTTP 401 in the test environment. A rebuilt bundle, upstream integration and physical-device execution remain unverified. No real credentials or device logs were used in testing.

## Run the checks

For the release controls, download the two JavaScript assets from the linked v3.3.2 release and keep their original filenames. Run the control script from this directory with Node.js:

```sh
WEATHERKIT_BUNDLE_DIR=/path/to/v3.3.2-assets node --test release-controls.mjs
```

For source-level verification, start with WeatherKit commit `c40e8f8a13c8304a7ef500cb74acc5948af14b3f` and the locked utility `@nsnanocat/util@2.7.4`. The public application patch omits two lines of context containing an upstream fallback token, together with their trailing context. Applying it to the pinned checkout produced byte-identical copies of all nine tested files.

```sh
# Run in the pinned WeatherKit checkout, with the locked dependencies available.
evidence_dir=/absolute/path/to/this/evidence/directory
git apply --unidiff-zero "$evidence_dir/weatherkit-v3.3.2.patch"
(cd node_modules/@nsnanocat/util && patch -p1 < "$evidence_dir/util-2.7.4.patch")
node --test tests/logPrivacy.test.mjs
node --test tests/honoWorkerAdapter.test.mjs tests/severeWeatherRewriteModules.test.mjs
```

[中文研究记录与发布文件哈希](README.zh-CN.md)
