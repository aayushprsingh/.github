# .github
Organization-level community health files for cubrid-lab

GitHub shows these files in a CUBRID Lab repository that has no file of its own. A repository's own file always wins, and the engineering rules here are not inherited (see [AGENTS.md](AGENTS.md)).

Read the [Human–Agent Open Source vision](docs/HUMAN_AGENT_COLLABORATION.md) for the organization's approach to open collaboration. Project-specific adoption, technical rules and release decisions remain local.

## Template change history

This repository has no releases, tags or changelog. The history of a template is its commit history; the pull request number at the end of a commit title leads to the discussion and its author.

| Template | Current source | History |
| --- | --- | --- |
| Issue forms | [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | [commits](https://github.com/cubrid-lab/.github/commits/main/.github/ISSUE_TEMPLATE) |
| Pull request template | [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | [commits](https://github.com/cubrid-lab/.github/commits/main/.github/PULL_REQUEST_TEMPLATE.md) |
| Contributing guide | [`CONTRIBUTING.md`](CONTRIBUTING.md) | [commits](https://github.com/cubrid-lab/.github/commits/main/CONTRIBUTING.md) |
| Code of conduct | [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | [commits](https://github.com/cubrid-lab/.github/commits/main/CODE_OF_CONDUCT.md) |
| Security policy | [`SECURITY.md`](SECURITY.md) | [commits](https://github.com/cubrid-lab/.github/commits/main/SECURITY.md) |
| Support | [`SUPPORT.md`](SUPPORT.md) | [commits](https://github.com/cubrid-lab/.github/commits/main/SUPPORT.md) |
| Reusable workflows | [`.github/workflows/`](.github/workflows/), [`workflow-templates/`](workflow-templates/) | [workflow commits](https://github.com/cubrid-lab/.github/commits/main/.github/workflows), [template commits](https://github.com/cubrid-lab/.github/commits/main/workflow-templates) |
| Labels | [`.github/labels.yml`](.github/labels.yml) | [commits](https://github.com/cubrid-lab/.github/commits/main/.github/labels.yml) |

Changes that a repository using these files may need to know about, all by [@yeongseon](https://github.com/yeongseon):

- 2026-11-21: the Improvement Idea issue form was added ([#94](https://github.com/cubrid-lab/.github/pull/94)).
- 2026-11-09: [`RELEASE_POLICY.md`](RELEASE_POLICY.md) was marked as deprecated ([#85](https://github.com/cubrid-lab/.github/pull/85)). It stays only so that old links work. Follow the release instructions of the repository that you release.
- 2026-10-15: the reusable [`doc-lint.yml`](.github/workflows/doc-lint.yml) workflow fails when the link checker itself fails ([#55](https://github.com/cubrid-lab/.github/pull/55)). Before, it reported that as success. A repository that pins an older commit gets this when it updates the pin.
- 2026-10-11: default bug report and feature request forms were added, and blank issues were turned off ([#51](https://github.com/cubrid-lab/.github/pull/51)).
- 2026-09-11: a shared label list and a weekly label audit were added ([#36](https://github.com/cubrid-lab/.github/pull/36)).
- 2026-08-06: the pull request template was added ([#21](https://github.com/cubrid-lab/.github/pull/21)).

GitHub uses none of the issue forms here in a repository that has its own `.github/ISSUE_TEMPLATE/` folder, so such a repository copies a change itself.
