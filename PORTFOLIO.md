# Portfolio guide

This guide suggests where to begin when reviewing the projects in this profile.

| Area | Repository | What to inspect |
| --- | --- | --- |
| Cloud migration detection | [cloudmigrate-guard](https://github.com/RanaAbrar521/cloudmigrate-guard) | Native CloudTrail ingestion, failed-action counterexamples, migration scoring, baseline separation, synthetic evaluation and the local dashboard |
| Identity security | [identity-log-triage](https://github.com/RanaAbrar521/identity-log-triage) | UTC normalization, deduplication, time-window boundaries, evidence handling and incomplete-input reporting |
| Cloud security | [cloud-posture-audit](https://github.com/RanaAbrar521/cloud-posture-audit) | The input contract, implemented checks, report explanations and treatment of missing configuration evidence |
| Recovery engineering | [restore-readiness-check](https://github.com/RanaAbrar521/restore-readiness-check) | Manifest validation, safe file traversal, content comparison, scan failures and output handling |
| Ransomware research | [ciphertell](https://github.com/RanaAbrar521/ciphertell) | File integrity approach, documented evaluations, recovery workflow and known limitations |
| Applied machine learning | [Cloud-Migration-Threat-Detection](https://github.com/RanaAbrar521/Cloud-Migration-Threat-Detection) | Evaluation protocol, observed versus unseen attack types, reproducibility and separation of reconstructed work from historical experiments |

## How to evaluate a project

Start with its README and included example. Read the input contract and limitations before interpreting the output. Run the documented tests, then inspect a boundary case or failure case in the implementation. Hosted test results are available through each repository's Actions tab where a workflow is configured.

The newer tools deliberately have narrow scopes and local examples. Their reports support an administrator's or investigator's decision; they do not certify an environment as secure or a recovery as complete.

## Research record

[Google Scholar](https://scholar.google.com/citations?user=0T4rB38AAAAJ) · [ORCID](https://orcid.org/0009-0001-4236-0069) · [LinkedIn](https://www.linkedin.com/in/muhammad-ibrar-04mh04/)

Project code, synthetic examples and research publications have separate evidence. A published paper's results should not be attributed to a new tool unless that repository explicitly documents the connection.
