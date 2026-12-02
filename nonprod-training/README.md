# Non-production delivery lab

Start with the [ten beginner lessons](BEGINNER.md). Each has a YAML example and a Word implementation guide. The integrated workflows are instructor references for later lessons.

## Architecture and scope

Use Test-sarang as the proposed nonprod repository. Assume a protected main branch, short-lived feature branches and one directory per environment. The included Python function is a disposable training workload. Days 1–5 need GitHub Actions and Python 3 on a Linux runner. They require no AWS resources. A repository admin and a second engineer with review access are needed to demonstrate enforcement.

After merge, a trusted job builds once, assumes a scoped AWS role through OIDC, publishes to ECR and records the digest. Each promotion PR changes the desired digest for one environment. Argo CD watches the merged desired state and reconciles it on EKS. A successful promotion requires the expected Git revision, workload digest, Synced and Healthy status, and the environment tests. A green CI run alone does not establish deployment success.

## Integrated instructor reference for later lessons

Use the contents of this folder as the repository root when the team approves a trial. Keep the dot directory. All five files can coexist. Days 1–4 expose manual dispatch on the default branch and workflow_call for Day 5. The assembled PR pipeline automatically exercises all four lessons. To teach on a feature branch before the first merge, use the Day 5 PR checks. Review the initial baseline with a peer before relying on its checks.

| Reference file number | Open and teach | Trainee exercise and expected evidence |
|---|---|---|
| 1 | day-01-event.yml. Trace event, workflow, job, runner and step. | Open a PR targeting main. Read the candidate SHA and run ID from Event boundary. Compare the test merge SHA with the feature tip. |
| 2 | day-02-ownership.yml, CODEOWNERS and PR template. | Replace each training placeholder with a real write-enabled owner. Assign platform owners to CI and release owners to preprod. Leave one placeholder for a red run, then fix it. The script checks file presence and placeholder removal. Verify actual reviewer routing separately in GitHub. |
| 3 | day-03-tests.yml and tests/test_service.py. | Run python -m unittest discover -s tests -v. Change the unavailable response from 503 to 200. Observe the failed assertion, restore it and link the passing check. |
| 4 | day-04-config.yml and ci/check_environments.py. | Run python ci/check_environments.py. Set staging replicas to 1, observe failure, restore 2. Rename a namespace and repeat. The JSON inventory teaches policy before Kubernetes overlays are introduced. |
| 5 | day-05-gate.yml. Follow workflow_call, needs and always(). | Require the exact Nonprod PR gate check after its first run. Repeat Day 3's failure and verify merging is blocked. Restore the test, obtain independent approval and verify eligibility. Save both run links and the reviewer decision. |

## Repository settings to demonstrate after review

1. Confirm the real default branch, repository owner, GitHub plan and collaborator access. For a private org repository verify Team or Enterprise capability for protected branches. Confirm private-repo licensing individually for merge queues, scanning, deployment protections and audit features before teaching those labs.
2. Under Settings → Actions choose read-only default workflow permissions, restrict permitted actions and disable workflow PR creation/approval for this starter. Review the checkout SHA against its upstream release and update to an organization-approved supported pin before adoption.
3. Under Settings → Rules → Rulesets (or Branches), target main. Require a PR, independent approval, code-owner approval, dismissal of stale approvals, resolved conversations and the observed Nonprod PR gate from GitHub Actions. Require an up-to-date branch or a supported merge queue. Block deletion and force pushes. Apply enforcement to administrators where supported and restrict bypass to an audited emergency process.
4. Have the instructor attempt a merge with failed CI and another with missing review. Record the refusal for each. Then verify a reviewed green change can merge. Protect the gate YAML, its called workflows, validation scripts, tests and ownership rules with trusted owners. CODEOWNERS requires an eligible owner with write access. Multiple owners on one line permit any listed owner to approve. Separate mandatory sign-offs need a separately enforced policy.
5. For a single-user private account, run the checks and invite an independent reviewer to complete the approval lab. Reviewers, license, retention periods, acceptable findings, network isolation and exception authorities must be agreed with the bank. This curriculum is a design proposal.

## Teaching plan

For each session, assign an implementer and a reviewer. Have the implementer predict the result, run the exercise, then record the revision and evidence in the PR. Have the reviewer explain the failure condition and recovery. Use synthetic fixtures throughout. Days 6–100 specify exercises and acceptance evidence for later workflow iterations.

| Day | Topic | Workflow example or acceptance exercise |
|---:|---|---|
| 1 | Say hello | Find the greeting in the log. Which button started the work? |
| 2 | Follow two steps | Predict the order before opening the log. Which message came last? |
| 3 | Name a step | Find Classroom job, then Open this message. Which label held the printed words? |
| 4 | Print two lines | Count the messages inside one step. How does this differ from Day 2? |
| 5 | Reuse a word | Find Blue in both messages. Which single setting would you change to Green? |
| 6 | Type a name | Start a new run with a different name. Which part of the message changes? |
| 7 | Pick from a list | Start again and choose Monday. How does a list differ from typing freely? |
| 8 | Read a failed check | Compare both runs. Which answer made the check pass? |
| 9 | Start from a pull request | Open the PR check. Who pressed Run workflow this time? |
| 10 | Read a proposed file | Find the words from your file in the PR log. Where did those words come from? |
| 11 | Restrict Actions | Allowlist the actions required by the lab and test an unlisted action. |
| 12 | Minimize token permissions | Review the permissions printed during job setup. |
| 13 | Review event trust | Diagram the privileges of PR, push and manual jobs. |
| 14 | Handle PR inputs | Pass a quote-containing synthetic title through an environment variable and print it safely. |
| 15 | Isolate runners | Document which runner group can reach private services and exclude PR jobs. |
| 16 | Set concurrency | Push two revisions and confirm the older validation is cancelled. |
| 17 | Bound runtime | Give a disposable slow job a one-minute timeout and observe failure. |
| 18 | Exercise merge candidates | Change main while a PR is open and validate the updated candidate. |
| 19 | Use a merge queue | On a supported plan enqueue two PRs and inspect merge_group checks. |
| 20 | Audit bypass | Review ruleset bypass access and record an approved exception owner. |
| 21 | Lint workflows | Run a pinned actionlint release against the five files. |
| 22 | Expand test coverage | Add an HTTP readiness handler and test both status codes. |
| 23 | Test supported runtimes | Run the same suite in a two-version Python matrix. |
| 24 | Lock dependencies | Add one reviewed library and enforce hash-checked installation. |
| 25 | Review dependency changes | Introduce a policy-disallowed dependency and inspect the PR finding. |
| 26 | Schedule updates | Configure Dependabot for Actions and review a pin update. |
| 27 | Scan source | Enable licensed CodeQL or an approved SAST scanner and triage a training finding. |
| 28 | Scan secrets | Use a scanner-provided dummy fixture and confirm redaction. |
| 29 | Review licenses | Reject a sample dependency outside the approved license list. |
| 30 | Manage exceptions | Give a sample finding an owner, rationale and expiry and test expiry. |
| 31 | Package the service | Build a minimal container and run the readiness tests against it. |
| 32 | Harden the image | Run as a numeric non-root user with a read-only root filesystem. |
| 33 | Pin the base image | Resolve the reviewed base to a digest and rebuild. |
| 34 | Build after merge | Trigger the trusted release job on push to protected main. |
| 35 | Configure AWS OIDC | Bind the role trust to the intended repository subject and STS audience. |
| 36 | Scope ECR access | Publish to the training repository using a short-lived role. |
| 37 | Record image identity | Resolve and record the ECR sha256 digest for the merge SHA. |
| 38 | Generate an SBOM | Produce SPDX JSON for the published digest. |
| 39 | Scan the image | Block promotion on a fixture that exceeds agreed severity thresholds. |
| 40 | Verify provenance | Verify the signed attestation identifies the expected repository, workflow and digest. |
| 41 | Design EKS placement | Draw the nonprod account, private subnets, cluster and four namespaces. |
| 42 | Separate identities | Map human access entries, controller permissions and workload service accounts. |
| 43 | Bootstrap Argo CD | Install a reviewed version into the training cluster and verify controller health. |
| 44 | Connect private Git | Configure read-only repository access and verify reconciliation. |
| 45 | Restrict AppProjects | Allow only the training repository, destinations and needed resource kinds. |
| 46 | Build a base manifest | Render a Deployment and Service with readiness probes. |
| 47 | Build overlays | Render each namespace and compare replicas and digest. |
| 48 | Validate manifests | Fail CI on a manifest that violates the target Kubernetes schema. |
| 49 | Apply admission policy | Reject a privileged training pod in a sandbox namespace. |
| 50 | Create dev Application | Point the Application at the dev overlay on protected main. |
| 51 | Open dev promotion | Propose the published digest in a dev-only PR. |
| 52 | Verify dev sync | Match Argo revision and running image to the reviewed promotion. |
| 53 | Run smoke tests | Check readiness through the dev service and store the outcome. |
| 54 | Promote to QA | Copy the verified dev digest into the QA overlay by PR. |
| 55 | Run integration tests | Exercise service and test database using synthetic data. |
| 56 | Test schema compatibility | Run old and new binaries against an additive migration. |
| 57 | Test API contracts | Reject a fixture that removes a required response field. |
| 58 | Collect QA approval | Attach test results and record the independent reviewer. |
| 59 | Promote to staging | Require the successful QA digest in the staging PR. |
| 60 | Exercise staging parity | Diff rendered settings against an approved parity checklist. |
| 61 | Test network policy | Confirm only declared service-to-service traffic is allowed. |
| 62 | Use workload identity | Grant a service account access to one training resource. |
| 63 | Mount runtime secrets | Reference a sandbox secret and verify logs omit its value. |
| 64 | Rotate a secret | Refresh credentials and confirm the service stays ready. |
| 65 | Set resource limits | Observe a controlled load test and tune requests. |
| 66 | Test autoscaling | Apply synthetic traffic and inspect replica changes. |
| 67 | Test disruption budgets | Drain a training node within the approved disruption budget. |
| 68 | Check availability zones | Inspect topology spread for staging replicas. |
| 69 | Test rollout health | Deploy a failing readiness probe and observe the stalled rollout. |
| 70 | Revert in Git | Revert the staging promotion and verify recovery at the previous digest. |
| 71 | Open preprod promotion | Require staging evidence and release-owner review. |
| 72 | Enforce separation of duties | Demonstrate the author cannot approve their own promotion. |
| 73 | Control deployment windows | Exercise an Argo sync window with a scheduled change. |
| 74 | Serialize promotions | Submit competing changes and reject stale source-digest evidence. |
| 75 | Prevent promotion jumps | Reject a preprod digest absent from successful staging history. |
| 76 | Validate signatures | Reject an unsigned training image through admission. |
| 77 | Protect evidence | Store a signed release record under restricted retention controls. |
| 78 | Test drift detection | Modify a disposable dev replica count and observe Argo status. |
| 79 | Exercise self-healing | Enable dev self-heal and verify reconciliation. |
| 80 | Review prune behavior | Remove a disposable resource in Git and inspect its lifecycle. |
| 81 | Monitor reconciliation | Alert on prolonged OutOfSync or Degraded applications. |
| 82 | Correlate logs | Trace a deployment revision through app and controller logs. |
| 83 | Measure service objectives | Evaluate an error-rate threshold on a synthetic rollout. |
| 84 | Test release freezes | Record who may authorize and expire a freeze override. |
| 85 | Audit AWS identity | Correlate a publish run with its CloudTrail role session. |
| 86 | Audit GitHub access | Review team membership, repository roles and bypass logs. |
| 87 | Review retention | Recover a selected release record within the bank-approved retention period. |
| 88 | Exercise credential revocation | Revoke sandbox Git access and restore reconciliation. |
| 89 | Recover the controller | Restore declarative Argo configuration into a disposable installation. |
| 90 | Recover service state | Restore synthetic data and measure recovery time and data loss. |
| 91 | Exercise registry failure | Simulate an unavailable training image and verify alert routing. |
| 92 | Exercise runner loss | Cancel a trusted build and retry without duplicate promotion. |
| 93 | Rehearse emergency changes | Execute an authorized lab exception and reconcile it in Git. |
| 94 | Measure delivery | Calculate lead time and failed deployment recovery time from sample records. |
| 95 | Review cost | Attribute runner minutes, ECR storage and EKS usage to the lab. |
| 96 | Conduct access recertification | Obtain owner sign-off for every privileged identity. |
| 97 | Run a tabletop | Trace a suspected compromised dependency through affected digests. |
| 98 | Run the capstone | Deliver one change through all four environments and revert preprod. |
| 99 | Design production controls | Draft separate production identities, repository ownership and approval policy. |
| 100 | Demonstrate and hand over | Have a second engineer reproduce the release and rollback using only the runbook. |

## Primary references

- [GitHub protected branches and plan availability](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Argo CD automated sync, prune and self-healing](https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/)
- [Amazon EKS identity and access management](https://docs.aws.amazon.com/eks/latest/best-practices/identity-and-access-management.html)
