# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project mostly adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased](https://gitlab.heigit.org/climate-action/plugins/walkability/-/compare/4.4.1...main)

### Changed

- Reintroduce path count check for AOI size limit ([#434](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/434))
- Set aoi size limit to area of bounding box of cologne (roughly) ([#433](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/433))
- Include all "fast" indicators in computation by default and allow only one "slow" indicator at a time ([#357](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/357))
- Adapt to changes in the `base_url` schema of openrouteservice-py 2.4.0 and mobility-tools 4.0.0, the new base url is now `https://api.heigit.org` requiring some but not all endpoints to prepend `/openrouteservice` to their path, this should not be part of a set base url.
- Reduce the resolution of the detour factors from h3 level 10 to level 9  ([$443](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/443))
- Speed `merge_similar_slopes` up based on implementation in mobility-tools and set segment length to 30 m ([#444](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/444))
- Reduce cache time from 24 weeks to 2 weeks ([#272](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/272))

### Removed
- Remove `merge_similar_slopes` and implement it in mobility-tools 4.1.0 ([#444](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/444))

### Fixed
- Fix detour factors in integration test and add assertion check for any artifact errors ([#370](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/370))

## [4.4.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.4.1) - 2026-11-16

### Fixed
- correctly classify benches without further osm tags as sheltered bench

## [4.4.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.4.0) - 2026-11-05

### Changed
- Set different color for path category "Cars of unknown speed"  ([#402](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/402))
- Reduced size of docker image by using python-slim, multi-stage build, and including only the required files
- Fix the greenness indicator failure caused by nan values ([347](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/347))
- Update CI and Dockerfile to simplify and correct poetry installing location
- Update the walkable paths with the public transport platforms ([#396](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/396))
- instead of requesting sheltered benches separately we now filter benches into sheltered and unsheltered based on their osm tags, ([#423](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/423))
- paths are now concatenated instead of handing around polygon and line paths separately, functions filter where necessary and raise errors if there is no suitable paths.
- test suite switch from approvaltests to pytest-approval
- prefix all test folders with `test_` to make them more clearly visible in folder overviews

### Fixed
- Add description to crossing indicator ([#424](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/424))

## [4.3.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.3.0) - 2026-09-10

### Added
- Minimal Pedestrian Crossing Indicator [#294](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/294)
- Add horizontal bar chart visualizing share of sheltered benches ([#384](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/384))
- AOI area constraint ([#398](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/398)
- Add a summary chart for the specific POIs in the comfort factor artifacts ([#378](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/378))

### Changed
- Remove tactile paving and variety of POIs from experimental indicators
- Renamed settings in `.env.base_template` and `.env.s3_template` in line with changes in mobility-tools and climatoology

### Removed
- Path count limit check

## [4.2.3](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.2.3) - 2026-08-26

### Added
- Tactile Paving summary chart ([#376](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/376))

### Changed
- Update ohsome py2 for the new API schema
- Add crossings to tactile paving analysis and otherwise limit it to platforms and stairs, simplify tactile paving categorisation ([#376](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/376))
- Remove the sheltered benches artifact and add them as points to the benches artifact ([#385](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/385))

## [4.2.2](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.2.2) - 2026-08-20

### Fixed
- updated ohsome-py2 for compatability with the latest ohsome v2 API release candidate

### Changed
- Color categories individually in POI summary chart ([#390](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/390))

### Removed
- Relative diversity index below POI summary artifact ([#391](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/391))

## [4.2.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.2.1) - 2026-08-18

### Added
- Add indicator on variety of POIs ([#330](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/330))

### Fixed
- Handle emtpy canopy_data tiles in tree shade computation ([#358](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/358))

## [4.2.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.2.0) - 2026-08-12

### Added
- Add average value to the detour factor histogram artifact ([#361](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/361))
- Option to use ohsome API v2 (by setting `FEATURE_FLAG_OHSOME2` and `OHSOME_BASE_URL`) ([#360](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/360))
- `FEATURE_FLAG_EXPERIMENTAL` environment variable to enable development of experimental features without always deploying them ([#374](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/374))
- \[Experimental\] An indicator mapping out the locations and walking distances to sheltered benches ([#331](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/331))
- \[Experimental\] Add tactile paving paths as an optional indicator ([#323](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/323))

### Fixed
- Remove the tree shade indicator from the comfort tag list ([#356](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/356))
- Update mobility-tools to v2.0.3 to fix slope for ohsome v1 and v2
- Define a fixed scale for the detour factor chart and change the histogram to a bar chart ([#365](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/365))

### Changed
- Demo computation uses smaller AOI, but includes all optional indicators except for slope ([#382](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/382))
- Update methodology with latest optional indicators ([#386](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/386))

### Removed
- `FEATURE_FLAG_SHADE` as an environment variable, because shade is now stable on prod ([#374](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/374))
- methodology_shade.md that was used only if shade feature flag was on ([#386](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/386))


## [4.1.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.1.1) - 2026-07-22

### Fixed
- Update `mobility_tools` dependency to contain fix for slope tiles not found
- Reduce `max_raster_size` for naturalness computation to avoid exceeding the per-minute processing unit quota of
  Sentinel Hub. This is a temporary fix
  pending [naturalness-utility#47](https://gitlab.heigit.org/climate-action/utilities/naturalness-utility/-/work_items/47)

## [4.1.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.1.0) - 2026-07-15

### Added
- Add an optional indicator for visualizing the paths with different kinds of lighting ([#327](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/327))

### Fixed
- Catch 413 error and also handle unknown ohsome
  errors ([#353](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/353))

## [4.0.3](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.0.3) - 2026-07-02

### Changed
- Make `max_path_limit` configurable and add it as environment variable ([#346](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/346))
- Renamed Shade indicator to Tree Shade ([#352](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/352))

### Fixed
- Analyse tree canopy tiles for shade in tiles to reduce RAM consumption ([#350](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/350))

## [4.0.2](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.0.2) - 2026-06-25

### Fixed
- Make sure `OperatorWorker.compute` correctly overrides climatoology method

## [4.0.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.0.1) - 2026-06-25

### Fixed
- Update climatoology to v 7.2.0 to fix bug with pmtile display

## [4.0.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/4.0.0) - 2026-06-24

### Added
- Reintroduce slope indicator based on mapterhorn high resolution elevation data ([#256](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/256))
- Introduce standalone mode with update to climatoology v7.1
- A map and a chart showing shaded paths
- Add shade to methodology, conditional on the feature flag ([#320](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/320))
- [Documentation](docs/environment_variables.md) for the available config options ([#311](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/311))
- An indicator mapping out the locations and walking distances to public toilets ([#328](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/328))

### Changed
- Update methodology of detour factors with release of mobility-tools v2.0
- Enable work on translations with update to climatoology v7.1
- `check_paths_count_limit` now raises an `InputValidationError` instead of a `ClimatoologyUserError` ([#309](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/309))
- Mark naturalness on paths in tunnels as 0 ([#335](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/335))
- Update the ohsome comfort (bench) filters by adding picnic tables, tables, loungers, and picnic sites, and excluding the temporary seasonal features ([#264](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/264))

### Fixed
- Introduce fall back to buffers for individual failed isochrone computations in comfort artifacts ([#293](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/293))
- Make sure miniscule paths below precision threshold introduced in clipping operations are actually removed and not carried through as empty `LineString` ([#301](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/301))
- Sort legend entries for horizontal bar charts to match the order of the chart data
- Add check for existence of visible paths ([#306](https://gitlab.heigit.org/climate-action/plugins/walkability/-/work_items/306))

## [3.0.4](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/3.0.4) - 2026-02-23

### Fixed
- Skip naturalness request for data with empty geometries ([#280](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/280))

### Changed
- Naturalness vector artifact is renamed to "Path Greenness" ([#283](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/283))
- Raise a `ClimatoologyUserError` if there's an error with Ohsome ([#287](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/287))
- Updated climatoology to version 7.0.3

### Removed
- all the shenanigans around accessing a private climatoology repository because that is now public

## [3.0.3](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/3.0.3) - 2025-10-29

### Added
- All frontend-accessible artifacts are now tagged

### Changed
- Detour Factors are now calculated from the mobility-tools library
- Detour Factors now only display bad areas ([#253](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/253))
- Updated the color of "benches" to make it more visible on the map ([#275](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/275))
- Rename path categories and related artifact titles for better clarity, aligning with hiBike.

### Fixed
- Fail Comfort Factors without failing the complete plugin ([#269](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/269))

## [3.0.2](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/3.0.2) - 2025-10-10

### Fix

- detour factor now handles (partly) inaccessible grid-cells by setting the inaccessible route to infinite
  distance ([#270](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/270))

### Changed

- updated `climatoology` to 6.4.4 containing a fix for naturalness bbox splitting
- Detour factors are now imported from the library [mobility-tools](https://gitlab.heigit.org/climate-action/utilities/mobility-tools)
- Detour artifacts are now categorised rather than continuous values.

## [3.0.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/3.0.1) - 2025-10-01

### Changed

- aoi limit check now happens based on ohsome count endpoint instead of downloading all data
  first ([#258](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/258))

## [3.0.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/3.0.0) - 2025-09-30

### Changed

- Path artifacts now contain OSM ids in their downloadable
  file ([#236](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/236))
- Remove Kaniko from bulid process ([#237](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/237))
- Add teaser to the plugin and restore the previous purpose
- Moved out settings for the openrouteservice to a settings file at `.env.ors`. See `.env.ors_template`

### Added
- An indicator mapping out the locations and walking distances to
  benches ([#30](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/30))
- An indicator mapping out the locations and walking distances to drinking water
  fountains ([#238](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/238))

### Fixed

- polygon and line paths with invalid line geometries get fixed properly now after the geometries get exploded to catch
  clipping issues ([#236](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/238))

### Removed

- Disabled Slope indicator as results did not prove sensible based on SRTM
  data ([#252](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/252))

## [2.1.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/2.1.1) - 2025-06-04

### Changed

- Updated climatoology to 6.4.2

## [2.1.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/2.1.0) - 2025-05-28

### Added

- A new detour indicator mapping the average ratio of the walking distance to the euclidian distance for cells in a
  hexgrid based on the ors directions and snapping
  endpoints ([#175](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/175), [#180](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/180))

### Changed

- "Not Walkable" paths are now split into two categories: "No access" and "Shared with cars above 50
  km/h" ([#204](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/204))
- Updated legend labels for path categories shared with cars to include speed limit instead of category label
- Renamed input field to select optional indicators, making computation parameters report more
  understandable ([#224](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/224))
- The Naturalness indicator now includes only NDVI and was thus renamed "Greenness".
- Private paths and other streets with restricted access are now hidden from display to avoid cluttering the maps and
  distracting from problems in the public street
  network ([#222](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/222))

- Docker builds now take the commit hash as an argument to avoid version collisions on
  staging ([#226](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/226))
- CI pipeline now includes test-coverage
  checks ([#225](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/225))
- Updated ruff and pre-commit configs for more
  checks ([#181](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/181))
- Removed unused geometry and path rating helper functions

### Fixed

- Fix invalid path geometries ([#223](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/223))

## [2.0.1](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/2.0.1) - 2025-05-14

### Changed

- New simplified icon
- Shorten description of the assessment tool

## [2.0.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/2.0.0) - 2025-05-13

### Changed

- Surface quality, surface type, smoothness, and naturalness now include polygon
  paths ([#203](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/203))
- Surface quality categories "excellent" and "good" were merged into a single category "
  good" ([138](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/138))
- Surface quality categories based on surface type now assume good road maintenance
  state ([138](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/138))
- Paths, where it is unclear if the user has to walk on the street, are now classified as '
  Unknown' ([144](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/144)). Before it was assumed, no
  sidewalk would be available.
- Summary charts of the sub-areas of the AOI are now horizontal stacked bar
  charts ([#209](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/209))
- Naturalness legend is now simpler and more
  concise ([#215](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/215))

- Remove default colormap from
  generate_colors ([#190](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/190))
- Update climatoology to 6.3.1: use `create_plotly_chart_artifact` and include `demo_input_parameters` in info

### Fixed

- Polished description of indicators:
    - naturalness ([#195](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/195))
    - surface quality ([#196](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/196))
    - walkable categories ([#197](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/197))
    - slope ([#200](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/200))
- Clean subregion names in areal summaries to deal with special
  characters ([#208](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/208))

- Filter ohsome boundaries to polygon geometries (in `summarise_by_area`), in case other geometry types make it through
  the ohsome API
- Fixed bug that threw error when calculating walkability for areas without polygon
  paths ([#87](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/87))

### Added

- New naturalness indicator, quantifying greenness (NDVI) and blueness (presence of water bodies) in a
  paths' immediate surroundings ([#21](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/21))
- New slope indicator depicting the slope in % of OSM ways based on openelevationservice (
  90x90m) ([#42](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/42))
- New smoothness and a new surface type indicator (components of the surface quality
  indicator) ([#172](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/172))
- Possibility for users to select which optional indicators to compute (slope and naturalness)

### Removed

- Node-based connectivity indicator in favor of a new hexgrid detour indicator to be included in next minor
  release ([#178](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/178))

## [1.1.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/1.1.0) - 2024-12-06

### Changed

- Connectivity is now a primary result of the plugin, on equal standing with the other indicators
- Changed colour scheme for connectivity result to `coolwarm`

- Added backend code for relations request
- Updated dependencies for climatoology (5.1.0 -> 6.0.2)

### Fixed

- Now connectivity indicator keeps "unwalkable" paths and assigns them connectivity of 0
- Connectivity legend inverted so that high connectivity values are on top

### Added

- Added edge cases like fords, designated lock gates, etc.

## [1.0.0](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/1.0.0) - 2024-10-14

### Changed

- Updated the naming of walkability
  categories ([#122](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/122)):
    - "Designated exclusive", "Dedicated Separated" and "Dedicated shared with bikes" categories combined and renamed "
      Designated"
    - Shared with motorized traffic categories now show speed limit range inside brackets
    - Inaccessible category renamed to "Not walkable"
    - Missing data category renamed to "Unknown"
- Used more color-blind friendly colormaps, switched to "equidistant" colormap

- Changed the way filtering is done. First, the full dataset is requested from OHSOME, and then the dataframe is
  filtered.
- Updated docker registry URL and dependencies.
- Climatoology updated (to 5.1.0).

### Added

- Pavement quality indicator first draft added.
- Added first draft and inverse distance weighing for connectivity indicator.

- Restricted ohsome test time, so that the plugin fails fast in case of ohsome issues.

### Fixed

- Defined service roads with bus=[designated, yes] as
  inaccessible. ([#121](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/121))
- Roads without sidewalk included in
  shared_with_high_speed. ([#125](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/125))
- Railway platforms removed from
  inaccessible. ([#114](https://gitlab.heigit.org/climate-action/plugins/walkability/-/issues/114))
- Changed explicit filter to not ignore sidewalks if there is a separate sidewalk on one side

- Paths split into lines and polygons.
- Used better naming for aggregation files to prevent collision.
- Updated ohsome-py to assert that the required name attribute is available in the boundary request.

## [Demo](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases/demo) - 2024-03-04

### Added

- Regional aggregation charts.
- Functionality to retrieve and display walkable paths.

## [Dummy](https://gitlab.heigit.org/climate-action/plugins/walkability/-/releases) - 2024-02-27

### Added

- Architecture of the Walkability plugin with sample output. Creates one walkability class with all paths in the area of
  interest colored blue.