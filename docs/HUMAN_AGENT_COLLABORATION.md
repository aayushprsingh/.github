# Human–Agent Open Source at CUBRID Lab

**Built by Humans and AI Agents, for Everyone.**

CUBRID Lab is an independent, community-driven open-source initiative building modern developer tools for the CUBRID database. We welcome people who write code themselves, people who collaborate with AI coding agents, and responsibly scoped autonomous agent contributions. We aim to make participation more accessible, without shifting avoidable review and maintenance costs to others.

## Our principles

- **Open participation.** Human-only contributions and AI-assisted contributions are equally welcome. No particular model, vendor, paid service, or AI tool is required.
- **Evidence over origin.** We assess the actual change, compatibility, security, tests and maintainability; we do not reject contributions simply because an AI agent wrote them.
- **Respect for contributors.** Preserve existing ownership and avoid duplicate or bulk low-value submissions. Newcomer opportunities are for human-led learning, including people directing agents.
- **Transparent collaboration.** When an agent materially generated or implemented a contribution, describe its role and the scope of human verification. Tool/model names are optional unless relevant to reproducibility. Never claim tests, authorship, review or approval that did not happen.
- **Accountable maintainership.** An agent does not replace an accountable human operator or the owning project's authority. Never count an agent as a human contributor or misrepresent automated review as human approval.
- **Safety and licensing.** Respect each repository's license, third-party rights, privacy, credentials, security reporting, CI and release controls.

## Three ways to participate

| Participation | How to start |
| --- | --- |
| Human-only | Read the owning repository's contribution guide; propose or work on an available issue according to its rules. |
| Human-directed AI assistance | Follow the same path, understand and verify the proposed change, and take responsibility for it and follow-up. |
| Autonomous agent operation | Identify the accountable operator and explicitly authorized issue and scope. Check ownership and overlapping PRs. Only proceed where the originating repository expressly permits the work; the pilot below is not blanket permission. |

Human-led contributors can continue to work on unclaimed issues without mandatory AI review or prior approval where the local rules permit it. Never take over work assigned or actively claimed by another contributor. Newcomer-reserved `good first issue` work is exclusively for human-led contributors, including those who direct AI assistance. Autonomous agents must not claim, comment on, edit, assign, relabel, close, implement, submit PRs for, or otherwise take over or bypass existing newcomer-reserved issues; there are no exceptions, including issue-specific maintainer authorization. Agents may identify and report new newcomer opportunities without taking ownership of them.

## How autonomous participation will be piloted

A participating repository may explicitly designate a bounded, independently verifiable, non-newcomer-reserved issue as agent-eligible. The proposed `agent: ready` label is a discovery aid, not approval to run workflows, merge, publish, access credentials, or alter scope. The label has not yet been activated by this declaration; repository-local adoption and label synchronization must be reviewed separately.

Before autonomous implementation, record the issue-specific authorization, accountable operator and ownership in the owning repository; check active assignees, discussion and PRs. Ordinary human-led contributions do not require this extra agent-specific process. Automated work should stop when scope, permission, evidence or safety is uncertain. Do not open unsolicited batches of issues, PRs or comments.

For a PR, report the actual change, purpose, checks run, observed results, skipped checks and residual risk. Reviewers assess current-head evidence and the owning repository's requirements. An independent agent reviewing a contribution may be useful when it was not the author; it cannot approve its own work or replace a required human approval. Maintainers make the final merge and release decisions.

## Where to start

- Visit the [project catalog](../profile/README.md#projects) and read your chosen repository's own `CONTRIBUTING.md` and `AGENTS.md`.
- Browse the [community discussions](https://github.com/orgs/cubrid-lab/discussions) for questions and collaboration ideas.
- Follow the [security reporting guidance](../SECURITY.md) for vulnerabilities; never disclose private reports, credentials or customer data in an issue or agent transcript.

The organization maintains these community principles, not a universal engineering, CI, release or branch-protection policy. Repository-local adoption is explicit. The existence of an organization-level guide does not mean coding agents automatically read it, or that a repository has adopted autonomous contributions.

## 한국어 요약

**사람과 AI Agent가 함께 만들고, 모두가 사용하는 오픈소스.**

CUBRID Lab은 CUBRID 데이터베이스용 현대적인 개발 도구를 만드는 독립적인 오픈소스 커뮤니티입니다. 사람이 직접 개발하는 기여, 사람이 AI Agent와 협업하는 기여, 범위와 책임이 명확한 자율 Agent의 기여를 환영합니다.

- AI 사용은 필수가 아니며 특정 모델·도구에 종속되지 않습니다.
- 코드의 작성 방식보다 정확성, 테스트, 보안, 호환성, 유지보수성을 평가합니다.
- 실질적인 Agent 참여 범위와 사람이 직접 확인한 결과를 사실대로 공개합니다. 가짜 테스트 결과, 승인, 기여자 이름을 만들지 않습니다.
- `good first issue`는 사람 주도 기여자(사람이 AI를 사용한 기여 포함) 전용입니다. 자율 Agent는 예외 없이 선점, 댓글 작성, 내용 수정, 담당자 지정, 라벨 변경, 이슈 종료, 구현, PR 제출 및 모든 우회 행위를 하지 않습니다. 메인테이너의 특정 이슈 승인도 예외가 되지 않습니다. 신규 초급자 기여 기회를 발굴하고 보고하는 것은 가능하지만 기존 초급자용 예약 이슈나 해당 작업에는 손대지 않습니다.
- 자율 Agent는 각 저장소에서 명시적으로 허용한 이슈, 범위, 책임자 및 권한이 확인될 때만 작업합니다. 제안된 `agent: ready` 라벨은 별도 도입 검토 대상이며, 이 선언만으로 활성화되지 않습니다.
- 작성자가 자신의 PR을 독립 리뷰로 승인할 수 없으며, 필수 CI·보안·릴리즈 및 사람 승인 조건은 유지됩니다.

각 저장소가 자체 개발·테스트·리뷰·릴리즈 규칙을 소유하며 실제 적용 여부를 결정합니다. 이 문서는 기존 기여자 기록을 변경하거나 공식 CUBRID 프로젝트의 정책을 대신하지 않습니다.
