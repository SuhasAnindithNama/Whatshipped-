# What shipped in demo-click

## Features

- Add `context_settings` parameter to `CliRunner.invoke` ([90a2973](https://github.com/pallets/click/commit/90a2973f85fffc4d8a20effb2bcdff3f394c5e62))
- Add a standalone application guide for Nuitka ([ff0c369](https://github.com/pallets/click/commit/ff0c3692a06e3bbf464ab31fe745cce02dfd16ca))
- Add `Parameter.spec` and deprecate `human_readable_name` ([9f0bcdf](https://github.com/pallets/click/commit/9f0bcdf0d868edfc71435cd0aac2dcc08cf94828))
- Add `Option.get_help_spec` to return the option's help left part ([271effb](https://github.com/pallets/click/commit/271effb3d96da5575eb527216ce3552bd7628fab))
- Add FAQ entry about tab completion in prompts ([cb43e05](https://github.com/pallets/click/commit/cb43e055741b2416bf3ec46b5f84b140cca23e18))
- Add FAQ entry about `edit()` returning immediately ([ce57b87](https://github.com/pallets/click/commit/ce57b87ac490ac8744491658d092bd86f571bf58))
- Add 'shtab' project to contribution list ([cc1e188](https://github.com/pallets/click/commit/cc1e188bf5ac6267c2a2a81e7b2c8ad7e55d2862))
- Add FAQ entry about `UnicodeEncodeError` on Windows ([131c86a](https://github.com/pallets/click/commit/131c86aadddfa5cb6dca8339c9d6294c4eacb8ac))
- 1 more changes in this area ([a1d8785](https://github.com/pallets/click/commit/a1d87858abd77fa8e3ffc204670ccd75b96c4781))

## Fixes

- Fix `show_envvar` output for a sequence or an empty `envvar` ([c53d373](https://github.com/pallets/click/commit/c53d3732b98c764932e146c007146ad402acb229))
- Fix short help abbreviation ([f67c2bb](https://github.com/pallets/click/commit/f67c2bb6c2f055c1c7a57cd46c3697fc26a7742e))
- Fix race condition on `KeyboardInterrupt` arriving in `Command.main()` ([fc518e4](https://github.com/pallets/click/commit/fc518e41218b447e875fe27244ae692c269bcb77))
- Fix `copy`, `deepcopy` and `pickle` of `Sentinel` members ([f58ca3e](https://github.com/pallets/click/commit/f58ca3e81424a35626c8a475eb59ab95589008ce))
- Resolve the pager command once, in `_pager_contextmanager` ([9835b0f](https://github.com/pallets/click/commit/9835b0f7612d1b1ea180a975fd6d24cf16791ba8))
- Fix docs and changelog ([0f4738d](https://github.com/pallets/click/commit/0f4738df88e3ea47c40a4a442103596a61cfee79))

## Docs

- Document Click UI scope and give `click-contrib` its own section ([94ad94f](https://github.com/pallets/click/commit/94ad94f33ca7e0a04748cf9c084e343e7a608dfa))
- Document `less` interruption behavior ([5c1963a](https://github.com/pallets/click/commit/5c1963ae06bf17094f67dcb8f64c089ef1e52209))
- Document calling a command as a regular function ([bb86cde](https://github.com/pallets/click/commit/bb86cdea6e83bc8e2711290eeffb4c8654baa7a3))
- Document completion of path in shells ([c4597ed](https://github.com/pallets/click/commit/c4597ed340477f3a69cfb8a9944149fab9d09b74))

## Tests and CI

- Drop `Sentinel.__copy__` and `__deepcopy__`, test its `object()` values ([34e513b](https://github.com/pallets/click/commit/34e513b402804d0ab489b586ab3d7eb90a261bda))
- Add Python 3.15 to the test matrix ([40134e1](https://github.com/pallets/click/commit/40134e1a8521d655984877abfbe80b87e3e67b49))
- Add more round-trip tests for `unstyle()` ([685dadf](https://github.com/pallets/click/commit/685dadf1499d785082ab2c0b8e7c226b200b968d))
- Split out types tests. ([b8a4486](https://github.com/pallets/click/commit/b8a4486d52083981babc1642449420db6b09662e))
- Test frozen types; Documents type conversion ([394088a](https://github.com/pallets/click/commit/394088a09a210c152a4295e4a493ffdebd4c5047))
- Run Flask's test suite in the nightly workflow ([3ee9309](https://github.com/pallets/click/commit/3ee9309b9c1804528842392c461526760bff0035))
- Parametrize deprecation tests and check targets ([10b43c2](https://github.com/pallets/click/commit/10b43c211b825181cb81ef383e8091fd41750150))

## Refactoring and maintenance

- Drop support for Python 3.10 ([a2b9b2f](https://github.com/pallets/click/commit/a2b9b2f29580aa253fdbc210718f047a1e98b916))
- Remove documentation changelog entry. ([1ff766d](https://github.com/pallets/click/commit/1ff766d6a38cf80d9b881e629ec5037e793c2bcf))
- Remove issue and PR references outside the changelog ([df7fe0b](https://github.com/pallets/click/commit/df7fe0b97297d07748dc2f88008e2bd136e0cf43))
- Bump `pypa/gh-action-pypi-publish` to `v1.14.3` ([9048ab0](https://github.com/pallets/click/commit/9048ab0c885f3a5a320f00559d0cbb8769113741))
- Remove unused bindings and constants from `_winconsole` ([94f17e2](https://github.com/pallets/click/commit/94f17e276fbdd7348b88b05170923ecacb7b32bf))
- Refactor pager stream handling; drop text/binary branching ([bc32a92](https://github.com/pallets/click/commit/bc32a92cd2ae77afb2352f79ebdf00997f35d333))
- Update all GitHub actions, fix thread locking ([0c9e836](https://github.com/pallets/click/commit/0c9e836c7c22f72492e82c448d1981b59a20795e))

## Other changes

- Use `t.Self` and `catch_warnings()` filter arguments ([8847720](https://github.com/pallets/click/commit/884772088134d701385458a99bb6da0a5bb80d42))
- The parameter receives an open file object, not a path ([cad9755](https://github.com/pallets/click/commit/cad975587f91ca2c9dde0ccaaaa75aa33a39554c))
- Help pages no longer break a line within a hyphenated word ([7996a89](https://github.com/pallets/click/commit/7996a89c5a4ce1c451e2e1c9c5a00eb0c844d4ce))
- Release version 8.5.1 ([cf19179](https://github.com/pallets/click/commit/cf19179e8e2fd54c601378cec9e0d21bb12b6fb1))
- Stop passing a deprecated command's help text through `gettext` ([c4dd0cd](https://github.com/pallets/click/commit/c4dd0cd968f61d0ee7a163af810bd695ed893ec3))
- Print `\x04` and `\x1a` input bytes as `^D` and `^Z` in `CliRunner` ([f8c5a8e](https://github.com/pallets/click/commit/f8c5a8efc17d01a9fb10bba961def4c3215ce369))
- Deprecate a parameter name that Click 9.0 will refuse or lower case ([b90faad](https://github.com/pallets/click/commit/b90faad1788bc030bb3320938f07c9189f42d7d0))
- Start 8.6.0. ([a59f7c6](https://github.com/pallets/click/commit/a59f7c624fb7272e37d97921047dab8bf3ff0675))
- 19 more changes in this area ([d036881](https://github.com/pallets/click/commit/d036881798e34289a49b18a5c550c7cf687e5a7a), [e2bddbc](https://github.com/pallets/click/commit/e2bddbc801dabc4efc3c3c1e32b53b3f938d3efc), [05f6fd0](https://github.com/pallets/click/commit/05f6fd0df4ecbd104eb7a229f9f185c2484dee69), [405a548](https://github.com/pallets/click/commit/405a5481e4dbd5022799993d787bd8446137d9a3) +15)

