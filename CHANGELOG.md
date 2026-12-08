# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/)
and this project adheres to [Semantic Versioning](https://semver.org/).

## [0.1.12] - 2026-12-08

### Chores

- uv lock --upgrade

### Features

- add is_final_release and roll back packaging in uv.lock (#145)

## [0.1.11] - 2026-12-04

### Chores

- uv lock --upgrade
- sync the managed files with the released templates (#134)
- sync the managed files with the released templates (#135)

### Documentation

- document local_version in api.md (#139)

### Features

- add release_version (#140)

## [0.1.10] - 2026-12-02

### Chores

- uv lock --upgrade
- sync the managed files with the released templates (#127)

### Documentation

- add NOTES.md for the live run (#125)

### Features

- add step_1 to the chain module (#118)
- add step_2 to the chain module (#119)
- add step_3 to the chain module (#120)
- add step_4 to the chain module (#121)
- add step_5 to the chain module (#122)
- add step_6 to the chain module (#123)
- add public_version and roll rich back in uv.lock (#128)

## [0.1.9] - 2026-11-28

### CI

- describe the github-config job in the ops workflow (#96)

### Chores

- uv lock --upgrade
- sync the managed files with the released templates (#104)
- lock pytest-xdist one release back, at 3.7.0 (#106)
- uv lock --upgrade
- sync the managed files with the released templates (#112)

### Documentation

- note the merge-review exemption probe (#97)

### Features

- add local_version and roll packaging back in uv.lock (#113)

## [0.1.8] - 2026-11-24

### CI

- read the automation App secrets from the automation environment (#82)

### Chores

- uv lock --upgrade
- sync the managed files with the released templates (#81)
- sync the managed files with the released templates (#88)

### Documentation

- note the first agent-submitted PR (#87)

### Features

- the daily agent audit (#85)
- add epoch_version and roll rich back to 14.2.0 in the lock (#89)

## [0.1.7] - 2026-11-23

### CI

- pass the App secrets to the shared docs workflows (#74)

### Chores

- uv lock --upgrade

### Features

- add is_devrelease and roll packaging back one release in the lock (#76)

## [0.1.6] - 2026-11-23

### Chores

- uv lock --upgrade

### Features

- add is_postrelease and roll rich back one release in the lock (#69)

## [0.1.5] - 2026-11-22

### CI

- stop granting actions: read to the security job (#45)

### Chores

- uv lock --upgrade

### Features

- add micro_version and roll rich back one release in the lock (#46)

## [0.1.4] - 2026-11-22

### Chores

- uv lock --upgrade

### Features

- add minor_version and roll rich back one release in the lock (#52)

## [0.1.3] - 2026-11-19

### Chores

- uv lock --upgrade

### Features

- add major_version and roll packaging back one release in the lock (#40)

## [0.1.2] - 2026-11-19

### CI

- pass the automation App secrets to the release (#30)

### Chores

- uv lock --upgrade

## [0.1.1] - 2026-11-18

### CI

- move the nightly ops cron to the 01:xx UTC hour (#12)

### Chores

- uv lock --upgrade
- sync the managed files with the released templates (#14)

### Documentation

- use the versioned /latest/ path in the API docs link (#16)

### Features

- add base_version and roll rich back in the lock (#21)

## [0.1.0] - 2026-11-14

### Chores

- step 3 - vergil.toml
- step 4 - config files
- step 6 - CI/CD workflows
- step 7 - docs site

### Features

- add the Python library program, tests, docs and README (#2)
- add is_prerelease and roll packaging back to 26.0 in the lock (#6)
