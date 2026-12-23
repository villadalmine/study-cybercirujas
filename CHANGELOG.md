# Changelog

## [0.6.12](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.11...v0.6.12) (2026-12-23)


### Features

* **site:** the study bot can use the student's own OpenAI-compatible server ([#366](https://github.com/villadalmine/study-cybercirujas/issues/366)) ([ef0e6a6](https://github.com/villadalmine/study-cybercirujas/commit/ef0e6a6a6620064e6ba1b52882d3dac3683b7e9d)), closes [#365](https://github.com/villadalmine/study-cybercirujas/issues/365)

## [0.6.11](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.10...v0.6.11) (2026-11-18)


### Features

* **lpic:** switch LPIC-1 and LPIC-2 to the canonical objective pages ([#357](https://github.com/villadalmine/study-cybercirujas/issues/357)) ([b45b195](https://github.com/villadalmine/study-cybercirujas/commit/b45b195e2ec0952609baf2d5d4ac24f5979addf0))
* **quality:** syntax-check fenced code blocks in the material ([#356](https://github.com/villadalmine/study-cybercirujas/issues/356)) ([7c5e748](https://github.com/villadalmine/study-cybercirujas/commit/7c5e7481da25cfa116b5cece6f38138b842cdca2))
* **quality:** validate cited sources and track rot in one issue ([#358](https://github.com/villadalmine/study-cybercirujas/issues/358)) ([ad32139](https://github.com/villadalmine/study-cybercirujas/commit/ad321392c62d0b5bcf9aa4b6696e691f011547a9))
* **upgrades:** curriculum_diff extract reads LPI objective pages (HTML) ([#350](https://github.com/villadalmine/study-cybercirujas/issues/350)) ([35004dc](https://github.com/villadalmine/study-cybercirujas/commit/35004dcd35de8411a2c7b5189a2f04eb35aa044b))
* **upgrades:** LPIC-1 and LPIC-2 canonical objective pages, spec and snapshots ([#354](https://github.com/villadalmine/study-cybercirujas/issues/354)) ([81e23be](https://github.com/villadalmine/study-cybercirujas/commit/81e23becf65e4b3ddd325911ec823fa56534d9b8))
* **upgrades:** switch writes topic weights from a snapshot's objective weights ([#355](https://github.com/villadalmine/study-cybercirujas/issues/355)) ([e1e8f61](https://github.com/villadalmine/study-cybercirujas/commit/e1e8f61cf2b97420ffbca6f96ac06abfd5d1fbc4))


### Bug Fixes

* **pipeline:** make batch skips topics already in an open PR or a topic_pr worktree ([#361](https://github.com/villadalmine/study-cybercirujas/issues/361)) ([374d50c](https://github.com/villadalmine/study-cybercirujas/commit/374d50c084ea55fc50890700e61a99e02125d039))
* **quality:** lab check credits only verifiable evidence, not a bare verified: ([#351](https://github.com/villadalmine/study-cybercirujas/issues/351)) ([2f952cc](https://github.com/villadalmine/study-cybercirujas/commit/2f952ccb55cd12bb843e8819336747e0fcab3ea3))
* **upgrades:** regenerate the closed cka-ckad-1.37 switch so switch --check is current ([#360](https://github.com/villadalmine/study-cybercirujas/issues/360)) ([ae5b590](https://github.com/villadalmine/study-cybercirujas/commit/ae5b5901f4c1cc5bbaf460a4646a53c4e97d6d21))
* **upgrades:** switch keeps the revalidated block of its first run ([#359](https://github.com/villadalmine/study-cybercirujas/issues/359)) ([b7ef861](https://github.com/villadalmine/study-cybercirujas/commit/b7ef86105ba6918d6cb4d3a9ea23c5bbcac73335))

## [0.6.10](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.9...v0.6.10) (2026-11-14)


### Features

* **labs:** fidelity gate for cloud labs, with provenance in lab.yaml ([#330](https://github.com/villadalmine/study-cybercirujas/issues/330)) ([630a5f2](https://github.com/villadalmine/study-cybercirujas/commit/630a5f2eba1e077db1ac09658de3435611026aae))
* **labs:** lab_fidelity.py pins AWS Emulator and indexes its fidelity data ([#326](https://github.com/villadalmine/study-cybercirujas/issues/326)) ([1f3e411](https://github.com/villadalmine/study-cybercirujas/commit/1f3e411884f688b781b69abf05dc36b49c1dc4d3))
* **nca-aiio:** 1.6 purpose and use cases of NVIDIA solutions, in English ([#313](https://github.com/villadalmine/study-cybercirujas/issues/313)) ([a2af631](https://github.com/villadalmine/study-cybercirujas/commit/a2af631cd86380d703c75a5af7b1def36789e24c))
* **nca-aiio:** 1.7 software components of the AI development life cycle, in English ([#315](https://github.com/villadalmine/study-cybercirujas/issues/315)) ([8edbbba](https://github.com/villadalmine/study-cybercirujas/commit/8edbbbac10632bfefa341cb50189986a89b91366))
* **nca-aiio:** 1.8 GPU and CPU architectures compared, in English ([#331](https://github.com/villadalmine/study-cybercirujas/issues/331)) ([aeadc66](https://github.com/villadalmine/study-cybercirujas/commit/aeadc6675123c6d605f29f46cee6952a9dfe3135))
* **nca-aiio:** 2.1 hardware requirements for AI training use cases, in English ([#333](https://github.com/villadalmine/study-cybercirujas/issues/333)) ([412a822](https://github.com/villadalmine/study-cybercirujas/commit/412a822dcb7be2ff419722de45d85551b16bbf78))
* **nca-aiio:** 2.10 the purpose and benefits of a DPU in a data center, in English ([#344](https://github.com/villadalmine/study-cybercirujas/issues/344)) ([8f8eb8c](https://github.com/villadalmine/study-cybercirujas/commit/8f8eb8c9daebddaf449d61d750018d0e33e9841f))
* **nca-aiio:** 2.2 scaling GPU infrastructure for different use cases, in English ([#335](https://github.com/villadalmine/study-cybercirujas/issues/335)) ([b08f8d8](https://github.com/villadalmine/study-cybercirujas/commit/b08f8d82afa4cbf18101eae82d921d57ac58cf94))
* **nca-aiio:** 2.3 data center power and cooling, in English ([#336](https://github.com/villadalmine/study-cybercirujas/issues/336)) ([6be0568](https://github.com/villadalmine/study-cybercirujas/commit/6be056879728d4615aa3e76a89361169a8fdd60c))
* **nca-aiio:** 2.4 on-premises versus cloud AI infrastructure, in English ([#337](https://github.com/villadalmine/study-cybercirujas/issues/337)) ([5e5f990](https://github.com/villadalmine/study-cybercirujas/commit/5e5f990fa640f48e527379a5426f136dbd3db607))
* **nca-aiio:** 2.5 components of an accelerated cluster, in English ([#338](https://github.com/villadalmine/study-cybercirujas/issues/338)) ([e64074f](https://github.com/villadalmine/study-cybercirujas/commit/e64074ff7dc5e7d91ad9d25c17a91bf17c71a4df))
* **nca-aiio:** 2.6 data center facility requirements, in English ([#340](https://github.com/villadalmine/study-cybercirujas/issues/340)) ([8af507d](https://github.com/villadalmine/study-cybercirujas/commit/8af507d2d6ccfed8045b5f9cb4cc9d2504b40d52))
* **nca-aiio:** 2.7 networking requirements for AI workloads, in English ([#341](https://github.com/villadalmine/study-cybercirujas/issues/341)) ([8b7dea6](https://github.com/villadalmine/study-cybercirujas/commit/8b7dea6a715225910254d58aff634aaf85407b9d))
* **nca-aiio:** 2.8 data center networking protocols and key concepts, in English ([#342](https://github.com/villadalmine/study-cybercirujas/issues/342)) ([e7c2fb4](https://github.com/villadalmine/study-cybercirujas/commit/e7c2fb4981f56108fdc4155eaf612ea7340e17ca))
* **nca-aiio:** 2.9 high-speed data center network options and their use cases, in English ([#343](https://github.com/villadalmine/study-cybercirujas/issues/343)) ([033dcce](https://github.com/villadalmine/study-cybercirujas/commit/033dccefe47b703076ed6cfbc40394dd31b41608))
* **nca-aiio:** 3.1 AI data center management and monitoring essentials, in English ([#345](https://github.com/villadalmine/study-cybercirujas/issues/345)) ([c22c980](https://github.com/villadalmine/study-cybercirujas/commit/c22c980784dd68bccede6c4d4b7961b90780a86b))
* **nca-aiio:** 3.2 AI cluster orchestration and job scheduling essentials, in English ([#346](https://github.com/villadalmine/study-cybercirujas/issues/346)) ([3578b97](https://github.com/villadalmine/study-cybercirujas/commit/3578b978c3bafff873ffe60a2cef518476bcb8fc))
* **nca-aiio:** 3.3 key measures and criteria for monitoring GPUs, in English ([#347](https://github.com/villadalmine/study-cybercirujas/issues/347)) ([17036c3](https://github.com/villadalmine/study-cybercirujas/commit/17036c388008040a6eb342b8ee773b978fd1f8ff))
* **nca-aiio:** 3.4 key considerations for virtualizing accelerated infrastructure, in English ([#348](https://github.com/villadalmine/study-cybercirujas/issues/348)) ([f609e06](https://github.com/villadalmine/study-cybercirujas/commit/f609e06a6224b6aac09214a32b0ecbdffc0f544b))

## [0.6.9](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.8...v0.6.9) (2026-11-13)


### Features

* **certs:** CKS follows the Kubernetes v1.37 curriculum ([#322](https://github.com/villadalmine/study-cybercirujas/issues/322)) ([4c3190c](https://github.com/villadalmine/study-cybercirujas/commit/4c3190c670f364f54842cc2c7bf35cf1b5861c9a))
* **cks:** bump the Kubernetes version in the CKS material, labs and citations to 1.37, by script ([#318](https://github.com/villadalmine/study-cybercirujas/issues/318)) ([4069e14](https://github.com/villadalmine/study-cybercirujas/commit/4069e14360771ad56c1b5758da7a3f1a85c9b0fb))
* **nca-aiio:** 1.4 why AI improved and spread so fast, English and Spanish ([#295](https://github.com/villadalmine/study-cybercirujas/issues/295)) ([c1c5335](https://github.com/villadalmine/study-cybercirujas/commit/c1c533544d81842e63a8e6d517b4c0e28f649183))
* **nca-aiio:** 1.5 key AI use cases and industries, English and Spanish ([#312](https://github.com/villadalmine/study-cybercirujas/issues/312)) ([432c371](https://github.com/villadalmine/study-cybercirujas/commit/432c3712ebaeb0e34b74ab586406e869e7723f9a))
* **upgrades:** upgrade_pins.py writes the pins file from live sources; CKS v1.37 pins ([#316](https://github.com/villadalmine/study-cybercirujas/issues/316)) ([a83ae68](https://github.com/villadalmine/study-cybercirujas/commit/a83ae688088da882ea5823ee93ae9fd5c23b8602))


### Bug Fixes

* **upgrade:** a record of how a transcript was made keeps its version ([#320](https://github.com/villadalmine/study-cybercirujas/issues/320)) ([0651f95](https://github.com/villadalmine/study-cybercirujas/commit/0651f957bd33c5cd17fb4cd11d6e05b3877ca361))
* **upgrade:** a version bump leaves dated facts alone and moves the banners, answers and citations it missed ([#319](https://github.com/villadalmine/study-cybercirujas/issues/319)) ([bd00960](https://github.com/villadalmine/study-cybercirujas/commit/bd00960f7aed078c5029bffbd081b3de8bef75fe))

## [0.6.8](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.7...v0.6.8) (2026-11-13)


### Features

* **certs:** CKNE follows the GA curriculum (2026-10-01) ([#306](https://github.com/villadalmine/study-cybercirujas/issues/306)) ([7f6aa3f](https://github.com/villadalmine/study-cybercirujas/commit/7f6aa3ffd93ff72c563f05b129d04dfdfc488d2d))
* **nca-aiio:** 1.3 AI, machine learning and deep learning, English and Spanish ([#292](https://github.com/villadalmine/study-cybercirujas/issues/292)) ([8a8bee9](https://github.com/villadalmine/study-cybercirujas/commit/8a8bee9e85e3b823cc370d834e771527262af4d8))
* **scripts:** curriculum upgrade switch + versioned milestones for exam-version ([#291](https://github.com/villadalmine/study-cybercirujas/issues/291)) ([#301](https://github.com/villadalmine/study-cybercirujas/issues/301)) ([3eda0dd](https://github.com/villadalmine/study-cybercirujas/commit/3eda0dde8b2dd1e7c8ea138e9213c868a91e5658))
* **scripts:** fix_citation.py replaces a moved URL in every language without re-translating ([#300](https://github.com/villadalmine/study-cybercirujas/issues/300)) ([6c506fa](https://github.com/villadalmine/study-cybercirujas/commit/6c506fa2163b5daa35fdaadd523d9a7b828d50cb))
* **scripts:** topic_pr.py puts one generated topic on its own PR branch ([#298](https://github.com/villadalmine/study-cybercirujas/issues/298)) ([905c0d9](https://github.com/villadalmine/study-cybercirujas/commit/905c0d9943da38472a2a5b66cbdd0e0916081a33))
* **upgrades:** freeze CKS v1.37 and open its upgrade window, with curriculum_diff window ([#290](https://github.com/villadalmine/study-cybercirujas/issues/290)) ([176bafd](https://github.com/villadalmine/study-cybercirujas/commit/176bafdbb27d0986075049d96db338ce8c158a5c))
* **upgrades:** freeze the CKNE GA curriculum and plan its upgrade from the beta ([#304](https://github.com/villadalmine/study-cybercirujas/issues/304)) ([e2d6c93](https://github.com/villadalmine/study-cybercirujas/commit/e2d6c93d6b1a3c257d073c6f88776911652d03ea))


### Bug Fixes

* **generator:** a generated lab honours the study-lab runner's contract ([#299](https://github.com/villadalmine/study-cybercirujas/issues/299)) ([2882d34](https://github.com/villadalmine/study-cybercirujas/commit/2882d34b98b9deb2eaafccc4dc712962d81920ba))
* **scripts:** close the CKNE switch's hand steps: unpublished citations, revalidation record, superseded notes ([#305](https://github.com/villadalmine/study-cybercirujas/issues/305)) ([4a983f8](https://github.com/villadalmine/study-cybercirujas/commit/4a983f834c9fceef3a0b5812ea85bfd9ae4218ef))
* **scripts:** switch moves the lab's title with the objective and guard accepts only that line ([#307](https://github.com/villadalmine/study-cybercirujas/issues/307)) ([e89948c](https://github.com/villadalmine/study-cybercirujas/commit/e89948c89657bf581a24bd704a7b324b249ee87e))

## [0.6.7](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.6...v0.6.7) (2026-11-11)


### Features

* **cli:** teach cert readings attaches the vendor's readings to the syllabus ([#280](https://github.com/villadalmine/study-cybercirujas/issues/280)) ([b0d968a](https://github.com/villadalmine/study-cybercirujas/commit/b0d968a87ac8a3b4428d198ff415941cff606967))
* **tracker:** read the links a study guide lists per domain ([#279](https://github.com/villadalmine/study-cybercirujas/issues/279)) ([e618c4a](https://github.com/villadalmine/study-cybercirujas/commit/e618c4ae38b7e4b4eb069dc27254252c093d4acb))
* **tracker:** sync the AI certifications (category: ai) ([#281](https://github.com/villadalmine/study-cybercirujas/issues/281)) ([142d132](https://github.com/villadalmine/study-cybercirujas/commit/142d1327f624acc395b65a3e0cc340e9d6bb6162))

## [0.6.6](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.5...v0.6.6) (2026-11-07)


### Features

* **nca-aiio:** author 1.2 architecture requirements in English with Gemini ([#270](https://github.com/villadalmine/study-cybercirujas/issues/270)) ([#275](https://github.com/villadalmine/study-cybercirujas/issues/275)) ([ac2d7ab](https://github.com/villadalmine/study-cybercirujas/commit/ac2d7abea150c0b536c0438d7c6d4c573d219fc5))

## [0.6.5](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.4...v0.6.5) (2026-11-07)


### Bug Fixes

* **generator:** isolate non-claude backend provenance and pin gemini model ([#272](https://github.com/villadalmine/study-cybercirujas/issues/272)) ([18df544](https://github.com/villadalmine/study-cybercirujas/commit/18df544cb71b903021149678bc94463fda936ef4))

## [0.6.4](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.3...v0.6.4) (2026-11-07)


### Features

* **nca-aiio:** 1.1 the NVIDIA software stack in an AI environment, English, claude-opus-5-5 ([#259](https://github.com/villadalmine/study-cybercirujas/issues/259)) ([6d41496](https://github.com/villadalmine/study-cybercirujas/commit/6d414962b6a7172aecce9a59b985f1beaa4e292b))


### Bug Fixes

* **pipeline:** declare claude-opus-5-5 at default effort, set with a new `steer.py model` ([#267](https://github.com/villadalmine/study-cybercirujas/issues/267)) ([ff32760](https://github.com/villadalmine/study-cybercirujas/commit/ff32760a74e9e2136d5ea8b0e1d0e75bd2887b49))
* **status:** STATUS.md and MODELS.md render from the tree only, the same bytes on any machine ([#266](https://github.com/villadalmine/study-cybercirujas/issues/266)) ([281e533](https://github.com/villadalmine/study-cybercirujas/commit/281e5339f9308cddb8652fc918e78dc8876366ec))


### Internals

* **release:** new content is a patch while 0.x, a breaking change the minor ([#264](https://github.com/villadalmine/study-cybercirujas/issues/264)) ([35b8ac1](https://github.com/villadalmine/study-cybercirujas/commit/35b8ac1ea391a8d7f569800e891d63b9c1431d93))

## [0.6.3](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.2...v0.6.3) (2026-10-27)


### Bug Fixes

* **ci:** check_pr and curriculum_diff follow-ups from earlier reviews ([#254](https://github.com/villadalmine/study-cybercirujas/issues/254)) ([45d75fa](https://github.com/villadalmine/study-cybercirujas/commit/45d75fa3d3c1e3ffed10447414dbfb7b86442838))
* **groundedness:** pin weights on load, one weight source, lazy model, undated review ([#252](https://github.com/villadalmine/study-cybercirujas/issues/252)) ([b24c5d7](https://github.com/villadalmine/study-cybercirujas/commit/b24c5d7e87c5774ae24a478b91301b004d0710e4))
* **lpic-1:** re-point the dead exam-102 objectives citations to the catalog's pinned page ([#257](https://github.com/villadalmine/study-cybercirujas/issues/257)) ([ae69e32](https://github.com/villadalmine/study-cybercirujas/commit/ae69e32429e459a6c6c1e43d4c901b3152696473))


### Documentation

* fix stale docs, comments and file modes from the umbrella follow-ups ([#253](https://github.com/villadalmine/study-cybercirujas/issues/253)) ([9038a78](https://github.com/villadalmine/study-cybercirujas/commit/9038a781b4f82064f61a9934c38bb4e62df2f5bf))

## [0.6.2](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.1...v0.6.2) (2026-10-26)


### Bug Fixes

* **ci:** check_pr follow-ups from earlier reviews (scope, provenance placeholder, docs impact, breaking changes) ([#249](https://github.com/villadalmine/study-cybercirujas/issues/249)) ([ae717f7](https://github.com/villadalmine/study-cybercirujas/commit/ae717f70afc8716dca8342e298908c42694e36da))

## [0.6.1](https://github.com/villadalmine/study-cybercirujas/compare/v0.6.0...v0.6.1) (2026-10-26)


### Bug Fixes

* **ci:** the Release PR fails while a feat or fix release has no human summary ([#243](https://github.com/villadalmine/study-cybercirujas/issues/243)) ([57bf65d](https://github.com/villadalmine/study-cybercirujas/commit/57bf65d8ae9a6dd130223ddead2ea392ff789698))


### Documentation

* AGENTS.md and HOW-IT-WORKS show the release-notes gate ([#245](https://github.com/villadalmine/study-cybercirujas/issues/245)) ([1fb0348](https://github.com/villadalmine/study-cybercirujas/commit/1fb034807a93c0d7f4a4b714560abc2474338611))


### Internals

* **pr:** every doc that names a changed file is updated or listed under Docs impact ([#246](https://github.com/villadalmine/study-cybercirujas/issues/246)) ([bfd2e12](https://github.com/villadalmine/study-cybercirujas/commit/bfd2e12d72c00db5885296888cfd5b04c994a1f2))

## [0.6.0](https://github.com/villadalmine/study-cybercirujas/compare/v0.5.1...v0.6.0) (2026-10-21)


### Features

* **labs:** evidence per target, one fixed list of targets and a validator ([#103](https://github.com/villadalmine/study-cybercirujas/issues/103)) ([#206](https://github.com/villadalmine/study-cybercirujas/issues/206)) ([955214d](https://github.com/villadalmine/study-cybercirujas/commit/955214d80088edada8167dbfab96bcfc3f42cd6d))
* **labs:** Killercoda is an optional channel, labs are tested or loaded-untested ([#211](https://github.com/villadalmine/study-cybercirujas/issues/211)) ([e659888](https://github.com/villadalmine/study-cybercirujas/commit/e6598885c80db31fb5250a52dd133a2b257ca854))


### Bug Fixes

* **ci:** settle the release milestone at release time from what shipped ([#239](https://github.com/villadalmine/study-cybercirujas/issues/239)) ([de006de](https://github.com/villadalmine/study-cybercirujas/commit/de006deecc5c34b42be7c49a84648908ed2c82d2))
* **labs:** lab_hash sorts by the path parts, so it is the same on every OS ([#241](https://github.com/villadalmine/study-cybercirujas/issues/241)) ([196e533](https://github.com/villadalmine/study-cybercirujas/commit/196e5335516580d61c65d6f0ed290a4cfc78ab98))


### Documentation

* cleanup, the root keeps only what tools expect; AGENTS.md, CHARTER.md, a short README, stale docs fixed ([#215](https://github.com/villadalmine/study-cybercirujas/issues/215)) ([51cfbb6](https://github.com/villadalmine/study-cybercirujas/commit/51cfbb64cf0d36196088789bff03a00afc17d327))
* HOW-IT-WORKS, GUARDRAILS and ISSUE-TO-RELEASE, the system in levels, the quality dimensions and the work flow ([#216](https://github.com/villadalmine/study-cybercirujas/issues/216)) ([7f036e3](https://github.com/villadalmine/study-cybercirujas/commit/7f036e340d2da79902bb3845595ac1867a6d8324))

## [0.5.1](https://github.com/villadalmine/study-cybercirujas/compare/v0.5.0...v0.5.1) (2026-10-21)


### Bug Fixes

* **ckad:** the CKAD citations and sources links name the pinned v1.37 curriculum ([#232](https://github.com/villadalmine/study-cybercirujas/issues/232)) ([988f00f](https://github.com/villadalmine/study-cybercirujas/commit/988f00f0b7d26867232d1608dc99811454895276))
* **cka:** the CKA citations and sources links name the pinned v1.37 curriculum ([#233](https://github.com/villadalmine/study-cybercirujas/issues/233)) ([547f416](https://github.com/villadalmine/study-cybercirujas/commit/547f416b344caad9a81a0e419a6a47d36d78d501))
* **guard:** a stamped meta.yaml may have its lang corrected to its directory's language ([#231](https://github.com/villadalmine/study-cybercirujas/issues/231)) ([35594d7](https://github.com/villadalmine/study-cybercirujas/commit/35594d73bb9a3b354b24d0e5c9d792d80c521d95))
* **lpi:** lpic-2 canonical objectives page is a reviewed spelling of the catalog alias ([#234](https://github.com/villadalmine/study-cybercirujas/issues/234)) ([2d42e19](https://github.com/villadalmine/study-cybercirujas/commit/2d42e190fe087b276426cd96463e6decfba9a249))
* **lpi:** the last consistency finding fixed, the baseline deleted: the gate is strict ([#236](https://github.com/villadalmine/study-cybercirujas/issues/236)) ([b9c0087](https://github.com/villadalmine/study-cybercirujas/commit/b9c0087891505963612bd1c83a29690ddc8a986f))


### Documentation

* **upgrades:** the Kubernetes 1.37 lab proofs, per target, with their logs ([#221](https://github.com/villadalmine/study-cybercirujas/issues/221)) ([8fcdfd8](https://github.com/villadalmine/study-cybercirujas/commit/8fcdfd8832ad86042fa0e4cc7007e5214c7abaa9))


### Internals

* **upgrades:** a consistency gate for curriculum citations and sources ([#230](https://github.com/villadalmine/study-cybercirujas/issues/230)) ([c9753ac](https://github.com/villadalmine/study-cybercirujas/commit/c9753ac61b0d15d81387e642e9b0e93578571ddf))

## [0.5.0](https://github.com/villadalmine/study-cybercirujas/compare/v0.4.0...v0.5.0) (2026-10-21)


### Features

* **catalog:** freeze the CKA and CKAD v1.37 syllabi, hash the vendor document, reference v1.37 as upstream ([#194](https://github.com/villadalmine/study-cybercirujas/issues/194)) ([5799f2c](https://github.com/villadalmine/study-cybercirujas/commit/5799f2cde8b76e9095bc1351fed8e53a529b6493))
* **catalog:** switch CKA and CKAD to Kubernetes v1.37 ([#203](https://github.com/villadalmine/study-cybercirujas/issues/203)) ([fefffcb](https://github.com/villadalmine/study-cybercirujas/commit/fefffcb34f1d5863e4966958ec842c00956fe5a1))
* **cka:** bump the Kubernetes version in the CKA labs to 1.37, by script ([#213](https://github.com/villadalmine/study-cybercirujas/issues/213)) ([db37874](https://github.com/villadalmine/study-cybercirujas/commit/db37874ee2a1bf1c4958a8276885becf87180332))
* **cka:** bump the Kubernetes version in the CKA material to 1.37, by script ([#202](https://github.com/villadalmine/study-cybercirujas/issues/202)) ([0957ca7](https://github.com/villadalmine/study-cybercirujas/commit/0957ca7141391cae718f4d734b052be359ecf294))
* **ckad:** bump the Kubernetes version in the CKAD labs to 1.37, by script ([#214](https://github.com/villadalmine/study-cybercirujas/issues/214)) ([a2e6739](https://github.com/villadalmine/study-cybercirujas/commit/a2e67397f133bfce187e1ee95ee7a2bf653f761b))
* **labs:** the k8s runner image on Kubernetes 1.37 (kubectl v1.37.1, kindest/node v1.37.0) ([#204](https://github.com/villadalmine/study-cybercirujas/issues/204)) ([ce2ae28](https://github.com/villadalmine/study-cybercirujas/commit/ce2ae28cd8f4a150e31fe84e51a5b334700da051))
* **scripts:** curriculum_diff.py guard, an upgrade PR changes only planned files, sections and lines ([#193](https://github.com/villadalmine/study-cybercirujas/issues/193)) ([e296a7f](https://github.com/villadalmine/study-cybercirujas/commit/e296a7ff926e977b25877e5ef61bbd944a9141fa))
* **scripts:** upgrade_versions.py, the scripted version bump with its pins ([#201](https://github.com/villadalmine/study-cybercirujas/issues/201)) ([0db1788](https://github.com/villadalmine/study-cybercirujas/commit/0db1788a8182324a0175b82ef2878a4cde1d6170))


### Bug Fixes

* **tracker:** sync writes the upstream block only while the published version is ahead ([#219](https://github.com/villadalmine/study-cybercirujas/issues/219)) ([849a4ad](https://github.com/villadalmine/study-cybercirujas/commit/849a4adb28fecc9b2ca2e42b97c62605b40e55f4))


### Documentation

* **audit:** publish the self-audit rubric and a comparison script ([#212](https://github.com/villadalmine/study-cybercirujas/issues/212)) ([1f5bfd4](https://github.com/villadalmine/study-cybercirujas/commit/1f5bfd442ef5794e224db7fa377699d5ccf606e6))
* **upgrades:** the CKA & CKAD v1.37 upgrade plan, generated, with its proof and efficiency ([#195](https://github.com/villadalmine/study-cybercirujas/issues/195)) ([2f87e92](https://github.com/villadalmine/study-cybercirujas/commit/2f87e9220c03380403c180c1c7859931697b9b24))


### Internals

* **release:** human release notes from NEXT.md, generated Thanks, reset PR ([#205](https://github.com/villadalmine/study-cybercirujas/issues/205)) ([980f054](https://github.com/villadalmine/study-cybercirujas/commit/980f05494dfa2b2d3967f52723d0a6e68de27bc7))

## [0.4.0](https://github.com/villadalmine/study-cybercirujas/compare/v0.3.0...v0.4.0) (2026-10-20)


### Features

* **labs:** a goals field in lab.yaml, shown in the Killercoda intro and Fix step ([#198](https://github.com/villadalmine/study-cybercirujas/issues/198)) ([06c1947](https://github.com/villadalmine/study-cybercirujas/commit/06c19473cb4ac82d9f90ebd18789530ffc6eece8))
* **labs:** declare risky labs in lab.yaml and confirm before lab up ([#184](https://github.com/villadalmine/study-cybercirujas/issues/184)) ([8ba6749](https://github.com/villadalmine/study-cybercirujas/commit/8ba6749cc5c9c20bf0e07f3d661b1babbbc8e0e1))
* **labs:** Killercoda banner says who tested the scenario there and when ([#153](https://github.com/villadalmine/study-cybercirujas/issues/153)) ([3a9ef06](https://github.com/villadalmine/study-cybercirujas/commit/3a9ef064ab980d5338472b39eb53f73cb08abfc7))
* **scripts:** curriculum_diff.py diff, old vs new syllabus as machine-readable JSON ([#191](https://github.com/villadalmine/study-cybercirujas/issues/191)) ([121ef81](https://github.com/villadalmine/study-cybercirujas/commit/121ef815902cdeba411ee31a31fd8409b802f0b8))
* **scripts:** curriculum_diff.py extract, a deterministic syllabus snapshot from the CNCF PDFs ([#190](https://github.com/villadalmine/study-cybercirujas/issues/190)) ([f845475](https://github.com/villadalmine/study-cybercirujas/commit/f845475ce48577fedb401fd0a90ab6e28aa37170))
* **scripts:** curriculum_diff.py plan, one class per topic and the sections and lines in scope ([#192](https://github.com/villadalmine/study-cybercirujas/issues/192)) ([5f97e84](https://github.com/villadalmine/study-cybercirujas/commit/5f97e84b62612983c1d6ef4effbc8fda9a671030))


### Bug Fixes

* **api:** 404 responses no longer include server file paths ([#177](https://github.com/villadalmine/study-cybercirujas/issues/177)) ([63ec10d](https://github.com/villadalmine/study-cybercirujas/commit/63ec10d1a494b5dd9db741c8e09be3fb644c0ea9))
* **ci:** release-please labels, manual dispatch, drop version.txt, narrow App token ([#147](https://github.com/villadalmine/study-cybercirujas/issues/147)) ([2422093](https://github.com/villadalmine/study-cybercirujas/commit/2422093b5d4fa8a56d1b63e44cd149a514acc2a5))
* **deploy:** require a real TEACH_SECRET when rendering the Helm chart ([#175](https://github.com/villadalmine/study-cybercirujas/issues/175)) ([7400708](https://github.com/villadalmine/study-cybercirujas/commit/7400708796d1945ed787572cb575625ac50b7e3c))
* **deploy:** run the app image as non-root, pin its base by digest and keep .env out of the build ([#176](https://github.com/villadalmine/study-cybercirujas/issues/176)) ([63c0149](https://github.com/villadalmine/study-cybercirujas/commit/63c014915c87e07e9744b2daf8e1975a9eb6334d))
* **killercoda:** pin the measured environment (kubeadm 1.36.1, Cilium, containerd 2.2.1, local-path) ([#162](https://github.com/villadalmine/study-cybercirujas/issues/162)) ([2440c3e](https://github.com/villadalmine/study-cybercirujas/commit/2440c3e3dde1c1364964320e70c70bec68a1aa67))
* **killercoda:** validate versions and URLs from killercoda_envs.yaml against an allowlist ([#174](https://github.com/villadalmine/study-cybercirujas/issues/174)) ([998c52e](https://github.com/villadalmine/study-cybercirujas/commit/998c52e8b3f306e2f332bbfd5ad2f19e44766b6b))
* **labs:** a date no Killercoda schedule row covers is a clear error, not a bare StopIteration ([#158](https://github.com/villadalmine/study-cybercirujas/issues/158)) ([61965e1](https://github.com/villadalmine/study-cybercirujas/commit/61965e1500c5effe4173750245a58da0567ccc6a))
* **labs:** build the runner image locally and pin its base images by digest ([#171](https://github.com/villadalmine/study-cybercirujas/issues/171)) ([a674ab1](https://github.com/villadalmine/study-cybercirujas/commit/a674ab124bc7599a0f92576ea3eeba0922f4dcc6))
* **labs:** ckad 4.4 verify exits 1 while the lab is broken, and add a fix verb ([#149](https://github.com/villadalmine/study-cybercirujas/issues/149)) ([84e9352](https://github.com/villadalmine/study-cybercirujas/commit/84e935232bada3faa3075de2c4ba4ec6a506ac92))
* **labs:** ckad 5.2 check exits 1 while the lab is broken, and add a fix verb ([#152](https://github.com/villadalmine/study-cybercirujas/issues/152)) ([cc98534](https://github.com/villadalmine/study-cybercirujas/commit/cc985343882e14330e2f27a76a4878f21f2c10dc))
* **labs:** cks 5.3 verify exits 1 while the lab is broken, and add a fix verb ([#156](https://github.com/villadalmine/study-cybercirujas/issues/156)) ([637f69d](https://github.com/villadalmine/study-cybercirujas/commit/637f69d2183ee7900dfd0554a35f29dbcddaafd7))
* **labs:** cnpa 2.1 verify propagates its exit status, and add a fix verb ([#163](https://github.com/villadalmine/study-cybercirujas/issues/163)) ([48f2077](https://github.com/villadalmine/study-cybercirujas/commit/48f20774967d1be10ea8cd1c52bb4f968420fd78))
* **labs:** cnpa 2.5 gets real verify, fix and cleanup verbs (verify was a no-op that exited 0) ([#165](https://github.com/villadalmine/study-cybercirujas/issues/165)) ([2225228](https://github.com/villadalmine/study-cybercirujas/commit/22252281b44b9435b154308bbb325fe7121d7bba))
* **labs:** cnpa 6.1 gets real verify, fix and cleanup verbs (verify was a no-op that exited 0) ([#168](https://github.com/villadalmine/study-cybercirujas/issues/168)) ([635617d](https://github.com/villadalmine/study-cybercirujas/commit/635617d1f2d6f868299b1f4bb2956bf3c7502c8f))
* **labs:** cnpe 2.3 verify exits 1 while the Service is down, and add a fix verb ([#164](https://github.com/villadalmine/study-cybercirujas/issues/164)) ([4018555](https://github.com/villadalmine/study-cybercirujas/commit/401855520a924587a5fc194f18d89e9b2767c069))
* **labs:** kcna 2.3 verify watches for restarts so it fails while the probe is broken, and add a fix verb ([#161](https://github.com/villadalmine/study-cybercirujas/issues/161)) ([6b7ef01](https://github.com/villadalmine/study-cybercirujas/commit/6b7ef01af03cc51d010a2c8f37ec06faf2fee050))
* **labs:** kubectl labs no longer run their script on the host by default ([#172](https://github.com/villadalmine/study-cybercirujas/issues/172)) ([5b84d8d](https://github.com/villadalmine/study-cybercirujas/commit/5b84d8d79c802a8e20a521ea37fdfedb2069b107))
* **labs:** lpic-2 200.1 tells the student its two goals ([#199](https://github.com/villadalmine/study-cybercirujas/issues/199)) ([0b82048](https://github.com/villadalmine/study-cybercirujas/commit/0b82048e1fc459caffe5aa4b472f69f8760f97f2))
* **labs:** otca 2.4 verify exits 1 while the logs signal is dead, and add fix and cleanup verbs ([#169](https://github.com/villadalmine/study-cybercirujas/issues/169)) ([7ad2be0](https://github.com/villadalmine/study-cybercirujas/commit/7ad2be0f5b9d45ebcd46e27aaf9b15c6df272eb8))
* **web:** escape lab summaries and catalog text in the web UI ([#170](https://github.com/villadalmine/study-cybercirujas/issues/170)) ([7464613](https://github.com/villadalmine/study-cybercirujas/commit/7464613505747e8bcf4af05073abc3dadd2f8a98))


### Documentation

* add a FAQ on how the ecosystem works, and keep it current ([#188](https://github.com/villadalmine/study-cybercirujas/issues/188)) ([3be8482](https://github.com/villadalmine/study-cybercirujas/commit/3be848206643fc3ceb92ef3fcc2c703ab53a83b5))
* credit project contributors ([#146](https://github.com/villadalmine/study-cybercirujas/issues/146)) ([c27ed7e](https://github.com/villadalmine/study-cybercirujas/commit/c27ed7e8e644d3ae59a655b242a10f62d1e269f2))
* **deploy:** add docs/DEPLOY.md, a self-contained Helm operator guide, and make site-tag ([#181](https://github.com/villadalmine/study-cybercirujas/issues/181)) ([9676e5f](https://github.com/villadalmine/study-cybercirujas/commit/9676e5f1f22a60981009f41a170d125194c1d314))
* **graph:** describe the graph rule as it runs now (main refreshes, a PR warns) ([#157](https://github.com/villadalmine/study-cybercirujas/issues/157)) ([e7a619a](https://github.com/villadalmine/study-cybercirujas/commit/e7a619ab2ac40b608dd01fd3bd134adde1ec8f9b))


### Internals

* **api:** cache catalog.load(); per-client rate limit shipped off in the chart ([#173](https://github.com/villadalmine/study-cybercirujas/issues/173)) ([45b601c](https://github.com/villadalmine/study-cybercirujas/commit/45b601c69362a3308b9559b677f19b1e8385a705))
* **api:** remove the unused require_subscriber dependency ([#182](https://github.com/villadalmine/study-cybercirujas/issues/182)) ([8040a8c](https://github.com/villadalmine/study-cybercirujas/commit/8040a8cef938f9e9309db0c838fb5d11a7d727f5))
* **deploy:** smoke-test the Helm chart on kind on every change under deploy/ ([#183](https://github.com/villadalmine/study-cybercirujas/issues/183)) ([2423a3d](https://github.com/villadalmine/study-cybercirujas/commit/2423a3df68e76d1796c32ecfa67254e05ade59ed))
* **docker:** publish the image for linux/amd64 and linux/arm64, with actions pinned by SHA ([#185](https://github.com/villadalmine/study-cybercirujas/issues/185)) ([b1a8a06](https://github.com/villadalmine/study-cybercirujas/commit/b1a8a060126b628eb87dcf269db1fc6263d118df))
* keep release milestones in step with merged PRs, closed issues and releases ([#189](https://github.com/villadalmine/study-cybercirujas/issues/189)) ([a5f6849](https://github.com/villadalmine/study-cybercirujas/commit/a5f68497e2dd86c68f0e7854a151c4c08f1a3712))
* **killercoda:** pass github.base_ref through env, not into the script text ([#159](https://github.com/villadalmine/study-cybercirujas/issues/159)) ([9cfce48](https://github.com/villadalmine/study-cybercirujas/commit/9cfce48a600e97b8eca95947d9a997f21fafadf4))
* pin every GitHub Action to a full commit SHA ([#179](https://github.com/villadalmine/study-cybercirujas/issues/179)) ([cb454ea](https://github.com/villadalmine/study-cybercirujas/commit/cb454ea6fc75a16913d67862dc72470960fca12e))
* **release:** release-please runs only on main, also when dispatched by hand ([#155](https://github.com/villadalmine/study-cybercirujas/issues/155)) ([511e451](https://github.com/villadalmine/study-cybercirujas/commit/511e4519cc184707360d451a2f6d51f0ebb1ce2f))

## [0.3.0](https://github.com/villadalmine/study-cybercirujas/compare/v0.2.0...v0.3.0) (2026-10-16)


### Features

* **github:** issue forms open with triage:needed, new idea form, contact links ([#137](https://github.com/villadalmine/study-cybercirujas/issues/137)) ([0b5a28b](https://github.com/villadalmine/study-cybercirujas/commit/0b5a28b081a7ef216f02a47272222c1f760a1e17))


### Internals

* **release:** release-please opens a Release PR; CHANGELOG.md moves to docs/HISTORY.md ([#144](https://github.com/villadalmine/study-cybercirujas/issues/144)) ([72b6727](https://github.com/villadalmine/study-cybercirujas/commit/72b6727654e0848f31fcd5f36305d3261f93c0dc))
* **triage:** triage:needed for outside issues and PRs, stale in debug-only, response times ([#138](https://github.com/villadalmine/study-cybercirujas/issues/138)) ([6dc1b88](https://github.com/villadalmine/study-cybercirujas/commit/6dc1b88d461fb520fa666dd2dea2699a5fc8f21f))

## Changelog

What changed in each release of study-cybercirujas, one section per version. This file is written by
[release-please](https://github.com/googleapis/release-please) from the Conventional Commit titles of the
merged pull requests and is never edited by hand: see [CONTRIBUTING.md](CONTRIBUTING.md#releases).

The dated record from before the first release (up to 2026-10-16) is frozen in
[docs/HISTORY.md](docs/HISTORY.md).
