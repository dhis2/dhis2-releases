# Patch 2.43.3 Release Note

- [Core updates](#core-updates)
  - [Features](#features)
  - [Bugs](#bugs)
- [App updates](#app-updates)

## Core updates

Changes made in the bundled applications are listed under [App updates](#app-updates).

### Features

#### [API] Analytics

- **[DHIS2-21710](https://dhis2.atlassian.net/browse/DHIS2-21710)** PeriodType label translation — also _[API] Metadata model_ and _[API] Translations_
- **[DHIS2-21989](https://dhis2.atlassian.net/browse/DHIS2-21989)** [Event/Enrollment/TE] [A] Verify/implement custom aggregation including stage DE and TEA
- **[DHIS2-21992](https://dhis2.atlassian.net/browse/DHIS2-21992)** Continuous analytics: add per-table-type update timestamps
- **[DHIS2-21980](https://dhis2.atlassian.net/browse/DHIS2-21980)** [Event/Enrollment] [Q/A] Introduce REGISTRATION_OU as dimension and filter
- **[DHIS2-22561](https://dhis2.atlassian.net/browse/DHIS2-22561)** [Event/Enrollment] [A] Allow the value data element to also be used as a dimension without a legend set
- **[DHIS2-22299](https://dhis2.atlassian.net/browse/DHIS2-22299)** [EventVisualization] Add programStage to value

#### [API] Job scheduler

- **[DHIS2-21330](https://dhis2.atlassian.net/browse/DHIS2-21330)** Add partial index to support the data value trim job

#### [API] Other

- **[DHIS2-22064](https://dhis2.atlassian.net/browse/DHIS2-22064)** Export DHIS2 version information as a Prometheus metric

#### [API] Program rules

- **[DHIS2-22180](https://dhis2.atlassian.net/browse/DHIS2-22180)** Support V{environment} — also _[API] Tracker_
- **[DHIS2-19774](https://dhis2.atlassian.net/browse/DHIS2-19774)** Provide better feedback on errors and warnings for program rule syntax

#### [API] Security

- **[DHIS2-19948](https://dhis2.atlassian.net/browse/DHIS2-19948)** Automatically enrolment and configuring of Android capture app OAuth clients

#### [App] Metadata Management App

- **[DHIS2-22044](https://dhis2.atlassian.net/browse/DHIS2-22044)** [METADATA MANAGEMENT APP]: resources add/edit

### Bugs

#### [API] Analytics

- **[DHIS2-22558](https://dhis2.atlassian.net/browse/DHIS2-22558)** [Event/Enrollment] [A] ENROLLMENT_OU and REGISTRATION_OU with org units at different levels fail with E7261 on aggregate endpoints
- **[DHIS2-22183](https://dhis2.atlassian.net/browse/DHIS2-22183)** Continuous analytics (lastYears=0) is slow with Doris
- **[DHIS2-21923](https://dhis2.atlassian.net/browse/DHIS2-21923)** Doris COMPLETENESS `removeUpdatedData()` still uses the federated-join-inside-DELETE pattern
- **[DHIS2-22118](https://dhis2.atlassian.net/browse/DHIS2-22118)** Analytics with specified number of last year to include brings empty data with multiple periods selected
- **[DHIS2-21995](https://dhis2.atlassian.net/browse/DHIS2-21995)** [Event/TE] [Q] Enrollment ou name should be sortable
- **[DHIS2-22303](https://dhis2.atlassian.net/browse/DHIS2-22303)** periodOffset indicators return wrong values when org unit comes before period in the request
- **[DHIS2-22504](https://dhis2.atlassian.net/browse/DHIS2-22504)** [Event] [Q] Program indicator condition fails with a SQL syntax error when counting pages
- **[DHIS2-22328](https://dhis2.atlassian.net/browse/DHIS2-22328)** Yearly analytics disabled by default on new blank v43 instances — also _[API] System configuration_
- **[DHIS2-22540](https://dhis2.atlassian.net/browse/DHIS2-22540)** [TE] [Q] Stage repetition still requires program.stage.element
- **[DHIS2-22513](https://dhis2.atlassian.net/browse/DHIS2-22513)** [Enrollment] [Q] ou, registrationou and registrationouname values are shifted when REGISTRATION_OU is combined with ou
- **[DHIS2-22258](https://dhis2.atlassian.net/browse/DHIS2-22258)** [Event] [A] Stage EVENT_STATUS without items does not filter on stage
- **[DHIS2-22562](https://dhis2.atlassian.net/browse/DHIS2-22562)** [Event] [Q/A] Stage data element dimension without items does not filter on stage
- **[DHIS2-22257](https://dhis2.atlassian.net/browse/DHIS2-22257)** [Event] [A] Two stage date dimensions are combined with OR instead of AND
- **[DHIS2-22501](https://dhis2.atlassian.net/browse/DHIS2-22501)** [Enrollment] [Q] Program indicator used as filter= with a condition fails or is ignored
- **[DHIS2-22503](https://dhis2.atlassian.net/browse/DHIS2-22503)** [Enrollment] [A] Program indicator conditions are ignored
- **[DHIS2-22365](https://dhis2.atlassian.net/browse/DHIS2-22365)** Doris: continuous analytics writes stale or empty tracked entity attribute values into event analytics tables
- **[DHIS2-22260](https://dhis2.atlassian.net/browse/DHIS2-22260)** [Event] [A] Date dimensions used as filter are treated as pe on event date
- **[DHIS2-22478](https://dhis2.atlassian.net/browse/DHIS2-22478)** [Enrollment] [Q] totalPages=true fails with a SQL syntax error when the request has a value filter or a date operator
- **[DHIS2-22502](https://dhis2.atlassian.net/browse/DHIS2-22502)** [Enrollment] [A] Program indicator dimension counts each enrollment once per event
- **[DHIS2-22518](https://dhis2.atlassian.net/browse/DHIS2-22518)** Analytics queries fail with NullPointerException when run as the system user (scheduled jobs)
- **[DHIS2-22420](https://dhis2.atlassian.net/browse/DHIS2-22420)** [Enrollment] [Q/A] `INCIDENT_DATE` with an operator fails with E7154
- **[DHIS2-22422](https://dhis2.atlassian.net/browse/DHIS2-22422)** [Analytics] Every "column does not exist" SQL error is reported as E7154 "Analytics tables are out of date", including code bugs
- **[DHIS2-22332](https://dhis2.atlassian.net/browse/DHIS2-22332)** [Enrollment] [Q/A] Scheduled and skipped events are ignored by program stage dimensions
- **[DHIS2-22253](https://dhis2.atlassian.net/browse/DHIS2-22253)** [Event] [A] INCIDENT_DATE filters on event date instead of enrollment occurred date
- **[DHIS2-22350](https://dhis2.atlassian.net/browse/DHIS2-22350)** [Enrollment] [Q/A] Stage EVENT_STATUS dimension returns no items in metaData
- **[DHIS2-22347](https://dhis2.atlassian.net/browse/DHIS2-22347)** [Enrollment] [Q/A] Category and COGS dimensions not in the program's category combo fail with a SQL error instead of a validation error
- **[DHIS2-22255](https://dhis2.atlassian.net/browse/DHIS2-22255)** [Event] [A] Stage org unit groups by enrollment org unit when ENROLLMENT_OU is present
- **[DHIS2-22378](https://dhis2.atlassian.net/browse/DHIS2-22378)** [Enrollment] [Q] totalPages=true fails with SQL error “column pi does not exist”
- **[DHIS2-22331](https://dhis2.atlassian.net/browse/DHIS2-22331)** [Enrollment] [Q/A] Enrollment date filters are ignored when a date dimension is present
- **[DHIS2-22346](https://dhis2.atlassian.net/browse/DHIS2-22346)** [Enrollment] [A] Org unit group set as dimension fails with a SQL error in enrollment aggregate
- **[DHIS2-21927](https://dhis2.atlassian.net/browse/DHIS2-21927)** Analytics table generation fails with "out of range for type double precision" when a TEXT/LONG_TEXT data element value resembles scientific notation
- **[DHIS2-21793](https://dhis2.atlassian.net/browse/DHIS2-21793)** Aggregate analytics subexpression queries generate PostgreSQL-specific SQL for Apache Doris
- **[DHIS2-22252](https://dhis2.atlassian.net/browse/DHIS2-22252)** [Event] [A] Analytics cache key ignores program stage and enrollment org unit
- **[DHIS2-22242](https://dhis2.atlassian.net/browse/DHIS2-22242)** [Event] [A] 500 error when analytics caching is enabled and skipMeta=true
- **[DHIS2-22243](https://dhis2.atlassian.net/browse/DHIS2-22243)** [Event] [A] Program-level date dimensions not included in metaData.dimensions when skipData=true
- **[DHIS2-22013](https://dhis2.atlassian.net/browse/DHIS2-22013)** DV shows NaN on totals with data set completeness variables

#### [API] Data Entry

- **[DHIS2-22124](https://dhis2.atlassian.net/browse/DHIS2-22124)** perf: Improve data entry key validation
- **[DHIS2-22226](https://dhis2.atlassian.net/browse/DHIS2-22226)** Superuser cannot delete data values for a closed org unit, even with force=true — also _[API] Data Import_
- **[DHIS2-21432](https://dhis2.atlassian.net/browse/DHIS2-21432)** Stale validation results in the Data Entry app (includes persisted validationresults)

#### [API] Data Import

- **[DHIS2-22471](https://dhis2.atlassian.net/browse/DHIS2-22471)** Data value import accepts periods beyond openFuturePeriods for users with F_EDIT_EXPIRED

#### [API] Data Integrity

- **[DHIS2-22427](https://dhis2.atlassian.net/browse/DHIS2-22427)** User org unit hierarchy integrity checks fail with count -1 when no user violates them, failing the DATA_INTEGRITY job
- **[DHIS2-22426](https://dhis2.atlassian.net/browse/DHIS2-22426)** User org unit hierarchy integrity checks flag users whose capture org unit is below their data view / TEI search org unit

#### [API] Data administration

- **[DHIS2-22616](https://dhis2.atlassian.net/browse/DHIS2-22616)** Data Administration: deleting a lock exception fails with 400 on 2.43+ (period missing from lockExceptions API) — also _[App] Data administration_
- **[DHIS2-22156](https://dhis2.atlassian.net/browse/DHIS2-22156)** Remove expired invitations is returning 500

#### [API] Metadata Gist

- **[DHIS2-22355](https://dhis2.atlassian.net/browse/DHIS2-22355)** perf: writing content output should avoid "per unit" memory allocation — also _[Core] Data Export_

#### [API] Metadata import-export

- **[DHIS2-22217](https://dhis2.atlassian.net/browse/DHIS2-22217)** PUT /api/organisationUnits/{id}/dataSets (and /programs) is very slow for org units in large data sets or programs, and changes every linked data set/program even when nothing changed
- **[DHIS2-22203](https://dhis2.atlassian.net/browse/DHIS2-22203)** Regenerating category option combos for a large category combo is slow

#### [API] Metadata model

- **[DHIS2-20613](https://dhis2.atlassian.net/browse/DHIS2-20613)** Slow PUT/PATCH updates of organisation unit groups with very many members — also _[API] Other_
- **[DHIS2-22383](https://dhis2.atlassian.net/browse/DHIS2-22383)** Org unit API: rootJunction=OR combines hierarchy and level limitations with filters, returning out-of-scope units
- **[DHIS2-22469](https://dhis2.atlassian.net/browse/DHIS2-22469)** Negated metadata filters on a collection return objects that have at least one non-matching element, instead of objects with no matching element
- **[DHIS2-20730](https://dhis2.atlassian.net/browse/DHIS2-20730)** Listing /api/dimensions/<category>/items returns a 400
- **[DHIS2-21925](https://dhis2.atlassian.net/browse/DHIS2-21925)** Visualization fails to open (500) when data dimension item sort order has a gap
- **[DHIS2-22381](https://dhis2.atlassian.net/browse/DHIS2-22381)** Saving metadata with a description longer than 255 characters fails with E4001 since 2.43
- **[DHIS2-22154](https://dhis2.atlassian.net/browse/DHIS2-22154)** Deleting an OptionGroup permanently deletes its member Option(s), not just the group

#### [API] Other

- **[DHIS2-21620](https://dhis2.atlassian.net/browse/DHIS2-21620)** Audit log archives are never compressed and grow unbounded (configured compression is dead code)
- **[DHIS2-18044](https://dhis2.atlassian.net/browse/DHIS2-18044)** Translation parameter should not have permanent effect on the DB_LOCALE user setting
- **[DHIS2-22354](https://dhis2.atlassian.net/browse/DHIS2-22354)** perf: Period.of must have performance characteristics of a value object — also _[Core] General_
- **[DHIS2-22310](https://dhis2.atlassian.net/browse/DHIS2-22310)** Follow-up analysis response time grows with the total number of data values in the database
- **[DHIS2-22296](https://dhis2.atlassian.net/browse/DHIS2-22296)** Org unit merge silently deletes the target's own data values when the target already has data
- **[DHIS2-22193](https://dhis2.atlassian.net/browse/DHIS2-22193)** Concurrent org unit merges can run at the same time and silently corrupt the org unit hierarchy or conflict on data
- **[DHIS2-22235](https://dhis2.atlassian.net/browse/DHIS2-22235)** Changing the sharing of a data set or org unit group is slow and writes a multi-MB audit log entry listing all of its org units
- **[DHIS2-19353](https://dhis2.atlassian.net/browse/DHIS2-19353)** Requests when logged out get redirected to an HTTP address, when it should be HTTPS

#### [API] Predictors

- **[DHIS2-17719](https://dhis2.atlassian.net/browse/DHIS2-17719)** Wrong calculation or parsing of aggregate functions in predictors — also _[App] Maintenance_
- **[DHIS2-21966](https://dhis2.atlassian.net/browse/DHIS2-21966)** Predictors with "Organisation units providing data" = SELECTED not working
- **[DHIS2-21748](https://dhis2.atlassian.net/browse/DHIS2-21748)** Creating a Predictor from a Program Indicator does not populate with the PI disaggregation

#### [API] Tracker

- **[DHIS2-22687](https://dhis2.atlassian.net/browse/DHIS2-22687)** Capture cannot register or enroll in programs with unique program attributes: unique check gets 400 E1003 — also _[App] Capture_
- **[DHIS2-22213](https://dhis2.atlassian.net/browse/DHIS2-22213)** [API] Enrollment AOC accepts CategoryOptions outside start/end date range
- **[DHIS2-22482](https://dhis2.atlassian.net/browse/DHIS2-22482)** Program rule ASSIGN doesn't work for high numbers
- **[DHIS2-21350](https://dhis2.atlassian.net/browse/DHIS2-21350)** GET /tracker/events — attribute value filter causes full program stage scan on large deployments
- **[DHIS2-22463](https://dhis2.atlassian.net/browse/DHIS2-22463)** Tracker import rejects USERNAME data element values on events with E1302 "Username could not be found"
- **[DHIS2-22430](https://dhis2.atlassian.net/browse/DHIS2-22430)** Event count ignores attribute filters when totalPages=true
- **[DHIS2-22370](https://dhis2.atlassian.net/browse/DHIS2-22370)** Filter accessible program owners
- **[DHIS2-22361](https://dhis2.atlassian.net/browse/DHIS2-22361)** Tracker importer accepts new events on a soft-deleted enrollment and stores them as live events
- **[DHIS2-22452](https://dhis2.atlassian.net/browse/DHIS2-22452)** Slow export of events: full scan of relationship items per event
- **[DHIS2-22457](https://dhis2.atlassian.net/browse/DHIS2-22457)** Slow relationships of a tracked entity: full scan of relationships
- **[DHIS2-22319](https://dhis2.atlassian.net/browse/DHIS2-22319)** Tracker JDBC import stores confidential TE attribute values unencrypted (encryptedvalue left NULL)
- **[DHIS2-22196](https://dhis2.atlassian.net/browse/DHIS2-22196)** Async tracker import returns job location without /api, so following it gives 404
- **[DHIS2-22301](https://dhis2.atlassian.net/browse/DHIS2-22301)** Tracker import 500: NPE in program rule engine when a TE's stored attribute value resolves to null
- **[DHIS2-21836](https://dhis2.atlassian.net/browse/DHIS2-21836)** Empty phone number or email address in org unit is preventing notification to be sent
- **[DHIS2-22245](https://dhis2.atlassian.net/browse/DHIS2-22245)** Tracker import fails with NullPointerException
- **[DHIS2-22241](https://dhis2.atlassian.net/browse/DHIS2-22241)** Tracker import accepts duplicate org unit scoped unique values when only an enrollment is sent
- **[DHIS2-22240](https://dhis2.atlassian.net/browse/DHIS2-22240)** Tracker import rejects unique value in different org units

#### [API] User

- **[DHIS2-22174](https://dhis2.atlassian.net/browse/DHIS2-22174)** Setting a password on an invited user leaves the account flagged as a pending invitation

#### [API] Validation

- **[DHIS2-18519](https://dhis2.atlassian.net/browse/DHIS2-18519)** Escaping characters are returned in expression description
- **[DHIS2-22490](https://dhis2.atlassian.net/browse/DHIS2-22490)** Validation rule analysis silently omits violations when run on more than 500 org units

#### [App] Job scheduler

- **[DHIS2-22413](https://dhis2.atlassian.net/browse/DHIS2-22413)** Predictor Scheduler run fail throws NullPointerException

#### [App] Metadata Management App

- **[DHIS2-22161](https://dhis2.atlassian.net/browse/DHIS2-22161)** Indicator group delete also deletes the related new indicator

#### [App] Reports

- **[DHIS2-20148](https://dhis2.atlassian.net/browse/DHIS2-20148)** Reports App – HTML Standard Reports fail when Period is set as variable (layout loads, but data values not fetched)

## App updates

The bundled applications below were updated between DHIS2 2.43.2.1 and 2.43.3.

| App | Versions | Changes |
| --- | --- | --- |
| [Aggregate Data Entry](#aggregate-data-entry) | 102.1.2 → 102.1.7 | 5 changes |
| [App Management](#app-management) | 100.5.1 → 100.5.2 | minor bug fixes |
| [Capture](#capture) | 107.3.1 → 107.9.7 | 24 changes |
| [Dashboard](#dashboard) | 101.7.1 → 101.7.5 | 4 changes |
| [Data Administration](#data-administration) | 100.2.0 → 100.2.1 | 1 change |
| [Data Visualizer](#data-visualizer) | 101.6.3 → 101.6.5 | 1 change |
| [Datastore](#datastore) | 100.5.0 → 100.5.2 | new translations |
| [Global Shell](#global-shell) | 1.12.3 → 1.13.4 | 1 change |
| [Import Export](#import-export) | 101.6.0 → 101.6.1 | minor bug fixes |
| [Login](#login) | 100.5.0 → 100.6.0 | 1 change |
| [Maps](#maps) | 101.17.3 → 101.18.0 | 3 changes |
| [Metadata Management](#metadata-management) | 0.179.0 → 0.185.0 | 12 changes |

### Aggregate Data Entry

[102.1.2 → 102.1.7](https://github.com/dhis2/aggregate-data-entry-app/compare/v102.1.2...v102.1.7)

#### Bug Fixes

- match org unit itself [DHIS2-21397](https://dhis2.atlassian.net/browse/DHIS2-21397) (#600)
- organisation unit tree and search list results [DHIS2-20446](https://dhis2.atlassian.net/browse/DHIS2-20446) (#606)
- search results non-level 1 [DHIS2-21397](https://dhis2.atlassian.net/browse/DHIS2-21397)
- styling with no data sets [DHIS2-21850](https://dhis2.atlassian.net/browse/DHIS2-21850) (#598)
- word min-max warning as a guideline, not a hard limit [DHIS2-19618](https://dhis2.atlassian.net/browse/DHIS2-19618) (#603)

### App Management

[100.5.1 → 100.5.2](https://github.com/dhis2/app-management-app/compare/v100.5.1...v100.5.2)

Includes minor bug fixes.

### Capture

[107.3.1 → 107.9.7](https://github.com/dhis2/capture-app/compare/v107.3.1...v107.9.7)

#### Features

- [DHIS2-18573](https://dhis2.atlassian.net/browse/DHIS2-18573) add UID header link to bulk operation error messages (#4665)
- [DHIS2-21635](https://dhis2.atlassian.net/browse/DHIS2-21635) Display custom terminology labels across UI (#4727)
- [DHIS2-21797](https://dhis2.atlassian.net/browse/DHIS2-21797) Enrollment AOC in the registration form (#4752)
- [DHIS2-21913](https://dhis2.atlassian.net/browse/DHIS2-21913) filter out non-accessible TEAs (#4675)
- [DHIS2-22165](https://dhis2.atlassian.net/browse/DHIS2-22165) Enrollment AOC in the enrollment widget (#4753)
- [DHIS2-22185](https://dhis2.atlassian.net/browse/DHIS2-22185) Use enableChangeLog for changelog toggling (#4795)

#### Bug Fixes

- [DHIS2-20459](https://dhis2.atlassian.net/browse/DHIS2-20459) Align Date, DateTime and Time value type fields (#4737)
- [DHIS2-21630](https://dhis2.atlassian.net/browse/DHIS2-21630) program rule assignment in scheduled events (#4758)
- [DHIS2-21654](https://dhis2.atlassian.net/browse/DHIS2-21654) mark hidden fields as untouched (#4831)
- [DHIS2-21902](https://dhis2.atlassian.net/browse/DHIS2-21902) Not count SKIPPED events against non-repeatable stage limit (#4744)
- [DHIS2-21942](https://dhis2.atlassian.net/browse/DHIS2-21942) Re-enroll button navigates to registration (#4739)
- [DHIS2-22112](https://dhis2.atlassian.net/browse/DHIS2-22112) allow rule engine orgunit to be undefined (#4779)
- [DHIS2-22117](https://dhis2.atlassian.net/browse/DHIS2-22117) Schedule button does not trigger missing org unit validation error (#4743)
- [DHIS2-22189](https://dhis2.atlassian.net/browse/DHIS2-22189) TEI search fails when the first attribute is non-searchable (#4756)
- [DHIS2-22189](https://dhis2.atlassian.net/browse/DHIS2-22189) resolve TEI search group by filtered index when first attribute is non-searchable
- [DHIS2-22190](https://dhis2.atlassian.net/browse/DHIS2-22190) keep a saved program stage working list selected until the URL catches up
- [DHIS2-22190](https://dhis2.atlassian.net/browse/DHIS2-22190) keep the saved working list selected when deleting it fails
- [DHIS2-22201](https://dhis2.atlassian.net/browse/DHIS2-22201) program rule z-score calculations (#4788)
- [DHIS2-22315](https://dhis2.atlassian.net/browse/DHIS2-22315) Complete checkbox is always disabled on a scheduled event (#4804)
- [DHIS2-22493](https://dhis2.atlassian.net/browse/DHIS2-22493) Program stage working lists deleted right after saving goes to the TEI endpoint (#4836)
- [LIBS-763](https://dhis2.atlassian.net/browse/LIBS-763) [DHIS2-21183](https://dhis2.atlassian.net/browse/DHIS2-21183) tackle slow typing in date fields (#4786)

#### Documentation

- [DHIS2-15916](https://dhis2.atlassian.net/browse/DHIS2-15916) fix related stages heading level in capture user guide (#4781)
- [DHIS2-22284](https://dhis2.atlassian.net/browse/DHIS2-22284) replace display front page list with the metadata management label (#4785)
- [DHIS2-22305](https://dhis2.atlassian.net/browse/DHIS2-22305) Update the Changelog docs for the new change history settings (#4794)

### Dashboard

[101.7.1 → 101.7.5](https://github.com/dhis2/dashboard-app/compare/v101.7.1...v101.7.5)

#### Bug Fixes

- fix regression where EV/ER items didn't load ([DHIS2-22618](https://dhis2.atlassian.net/browse/DHIS2-22618)) (#3369)
- show a message for non authorised plugins [DHIS2-22363](https://dhis2.atlassian.net/browse/DHIS2-22363) (#3346)
- upgrade analytics to get the org unit apostrophe fix ([DHIS2-17302](https://dhis2.atlassian.net/browse/DHIS2-17302)) (#3372)

#### Documentation

- document text box markdown support ([DHIS2-20008](https://dhis2.atlassian.net/browse/DHIS2-20008)) (#3334)

### Data Administration

[100.2.0 → 100.2.1](https://github.com/dhis2/data-administration-app/compare/v100.2.0...v100.2.1)

#### Bug Fixes

- use old mainteanance app links prior to v41 [DHIS2-22004](https://dhis2.atlassian.net/browse/DHIS2-22004) (#1290)

### Data Visualizer

[101.6.3 → 101.6.5](https://github.com/dhis2/data-visualizer-app/compare/v101.6.3...v101.6.5)

#### Bug Fixes

- respect short name display property in org unit tree [DHIS2-21562](https://dhis2.atlassian.net/browse/DHIS2-21562) (#3478)

### Datastore

[100.5.0 → 100.5.2](https://github.com/dhis2/datastore-app/compare/v100.5.0...v100.5.2)

Includes new translations.

### Global Shell

[1.12.3 → 1.13.4](https://github.com/dhis2/global-shell-app/compare/v1.12.3...v1.13.4)

#### Features

- header-bar: add expandable notification dot indicator [LIBS-868](https://dhis2.atlassian.net/browse/LIBS-868)

### Import Export

[101.6.0 → 101.6.1](https://github.com/dhis2/import-export-app/compare/v101.6.0...v101.6.1)

Includes minor bug fixes.

### Login

[100.5.0 → 100.6.0](https://github.com/dhis2/login-app/compare/v100.5.0...v100.6.0)

#### Features

- update account status messages [DHIS2-22167](https://dhis2.atlassian.net/browse/DHIS2-22167) (#80)

### Maps

[101.17.3 → 101.18.0](https://github.com/dhis2/maps-app/compare/v101.17.3...v101.18.0)

#### Features

- faster and more reliable tracked entity layers [DHIS2-16362](https://dhis2.atlassian.net/browse/DHIS2-16362) (#3835)

#### Bug Fixes

- show Earth Engine layers in dashboard map items on 2.43+ [DHIS2-22188](https://dhis2.atlassian.net/browse/DHIS2-22188)
- support more scripts in map labels [DHIS2-21946](https://dhis2.atlassian.net/browse/DHIS2-21946) (#3766)

### Metadata Management

[0.179.0 → 0.185.0](https://github.com/dhis2/metadata-management-app/compare/v0.179.0...v0.185.0)

#### Features

- [DHIS2-21796](https://dhis2.atlassian.net/browse/DHIS2-21796) Add enrollment category combination field (#1041)
- [DHIS2-22184](https://dhis2.atlassian.net/browse/DHIS2-22184) Changelog toggle for TET and program (#1046)
- add bulk delete action to section list toolbar [DHIS2-22045](https://dhis2.atlassian.net/browse/DHIS2-22045)
- add color symbol picker to orgUnitGroup [DHIS2-22040](https://dhis2.atlassian.net/browse/DHIS2-22040) (#1044)
- add d2:log and d2:exponent to program rule expression builder [DHIS2-21809](https://dhis2.atlassian.net/browse/DHIS2-21809) [DHIS2-21983](https://dhis2.atlassian.net/browse/DHIS2-21983) (#1025)

#### Bug Fixes

- [DHIS2-22279](https://dhis2.atlassian.net/browse/DHIS2-22279) Use location type on program stage for event programs (#1055)
- data set cloning fixes [DHIS2-21720](https://dhis2.atlassian.net/browse/DHIS2-21720) (#1040)
- default pi boundaries [DHIS2-22231](https://dhis2.atlassian.net/browse/DHIS2-22231) (#1054)
- disable section reordering for data set clone [DHIS2-21270](https://dhis2.atlassian.net/browse/DHIS2-21270) (#1045)
- organisation unit saving [DHIS2-22216](https://dhis2.atlassian.net/browse/DHIS2-22216) (#1049)
- remove path and level in clone [DHIS2-22127](https://dhis2.atlassian.net/browse/DHIS2-22127) (#1048)
- remove provided elsewhere events [DHIS2-22096](https://dhis2.atlassian.net/browse/DHIS2-22096) (#1043)

Newly bundled: Individual Data Visualizer.
