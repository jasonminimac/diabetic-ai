# GitHub: Org vs. Personal Account — Recommendation
**Author:** MVP Engineer  
**Date:** 2026-03-18  
**Status:** Clarification for Founder (Seb)

---

## Summary Recommendation

**Start with a personal account. Create repositories under Seb's GitHub account for Phase 1.**

A GitHub organization is NOT necessary for Phase 1. Personal account repos are simpler, faster to set up, and migration to an org later is straightforward.

---

## 1. Recommendation: Personal Account for Phase 1

**Use Seb's personal GitHub account. Create the repos there. Ship the MVP.**

This is the right call for Phase 1 because:
- The team is a solo founder (Seb) + AI agents (subagents, not human collaborators)
- No contractors or external developers need repo access yet
- Org features (fine-grained team permissions, org-level secrets, audit logs) add overhead without benefit now
- GitHub Actions works identically on personal repos and org repos — zero CI/CD impact

---

## 2. Justification & Tradeoffs

### Personal Account — Pros
- **Zero setup overhead** — repos are immediately available, no billing configuration
- **GitHub Actions included** — 2,000 minutes/month free on public repos; 500 minutes/month on private repos (free tier); same as org
- **Full admin control** — Seb owns everything, no org admin overhead
- **Secrets management** — repo-level and (with free GitHub account) environment-level secrets work fine
- **Branch protection** — available on personal account repos (require PR review, status checks)
- **GitHub Pages, Packages** — available
- **No cost difference** at the scale of 1–5 repos with 1 developer

### Personal Account — Cons
- **Can't add team members under an org structure** — if you hire a developer in Phase 2, you add them as a collaborator to individual repos (fine for Phase 1, slightly clunky for larger teams)
- **No org-level SSO or SAML** — irrelevant at this stage
- **Repo names like `seb/diabetic-ai-backend`** instead of `diabetic-ai/diabetic-ai-backend` — minor aesthetics only

### GitHub Org — Pros
- Cleaner branding (`github.com/diabetic-ai/...`)
- Team management (add/remove developers to multiple repos at once)
- Org-level secrets (share one `DEXCOM_CLIENT_SECRET` across repos without duplicating)
- Org-level audit log

### GitHub Org — Cons
- **Extra setup step** — create org, configure billing, set up teams
- **Private repos need paid plan** — GitHub Team ($4/user/month) for private repos in an org. Free org only gets public repos.
  - **Important:** If repos are private (which they should be for a health app), you'd need to pay immediately for an org. Personal account gets unlimited private repos for free.
- No real benefit until you have human team members

**Bottom line for Phase 1:** The org's main value is team management and branding. Since there are no human team members yet and the project is pre-revenue, an org adds cost and complexity with no benefit.

---

## 3. Migration Path: Personal → Org (When You're Ready)

**Yes, migration is seamless.** GitHub provides a built-in "Transfer repository" feature.

**When to migrate:** When you hire your first human developer, or when you close seed funding and want professional branding.

**How to migrate (when the time comes):**

1. **Create the GitHub organization**
   - Go to https://github.com/organizations/new
   - Choose org name (e.g., `diabetic-ai`)
   - Select plan: Free (public repos) or Team ($4/user/month for private)

2. **Transfer each repository**
   - In each repo: Settings → Danger Zone → Transfer ownership
   - Transfer from `seb` to `diabetic-ai`
   - Takes ~30 seconds per repo

3. **GitHub automatically sets up redirects**
   - Old URLs (`github.com/seb/diabetic-ai-backend`) redirect to new org URLs for 1 year
   - No broken links, no developer disruption

4. **Update CI/CD references**
   - GitHub Actions workflows reference repo-relative paths — these don't change
   - Update any hardcoded org/user in workflow files (e.g., `docker.io/seb/...` image names)
   - Update AWS ECR image URIs if any reference the GitHub repo name

5. **Invite team members to org**
   - Add developers as org members, assign to teams
   - Grant appropriate repo access

**Disruption level: Minimal.** The transfer takes minutes per repo. CI/CD pipelines continue working. The only manual step is updating any external references (e.g., documentation links, README badges).

---

## 4. Practical Setup: Personal Account Repos for Phase 1

**Recommended repo structure:**

```
github.com/[seb-username]/
├── diabetic-ai-backend       # Node.js API (private)
├── diabetic-ai-mobile        # React Native app (private)
├── diabetic-ai-infra         # Terraform infrastructure (private)
└── diabetic-ai-ml            # ML/analytics code (private)
```

**Step-by-step setup:**

### Step 1: Create repos
- Go to https://github.com/new
- Create each repo as **Private**
- Initialize with README
- Add `.gitignore` for Node/Python as appropriate

### Step 2: Set up branch protection on `main`
For each repo:
- Settings → Branches → Add branch protection rule
- Pattern: `main`
- ✅ Require a pull request before merging
- ✅ Require status checks to pass (CI)
- ✅ Dismiss stale reviews on new commits
- ✅ Restrict pushes to main (no force pushes)

### Step 3: Configure repo-level secrets (for CI/CD)
For each repo that deploys to AWS:
- Settings → Secrets and variables → Actions
- Add:
  - `AWS_ACCESS_KEY_ID`
  - `AWS_SECRET_ACCESS_KEY`
  - `AWS_REGION`
  - `DATABASE_URL` (staging)
  - `DEXCOM_CLIENT_ID`
  - `DEXCOM_CLIENT_SECRET`
  - `JWT_SECRET`

### Step 4: Set up environments (optional but recommended)
- Settings → Environments
- Create `staging` and `production` environments
- Assign environment-specific secrets
- Require approval for production deploys

### Step 5: Enable GitHub Actions
- Create `.github/workflows/` directory in each repo
- See CI/CD setup below

---

## 5. CI/CD Impact: GitHub Actions Works Identically

**There is zero functional difference between GitHub Actions on personal repos vs. org repos.** Both support:

- Push/PR triggers
- Environment secrets
- Deployment to AWS (Fargate, ECR)
- Docker builds
- Test runners
- Branch protection status checks

**Week 2 deployment pipeline (personal account):**

```yaml
# .github/workflows/deploy-staging.yml
name: Deploy to Staging

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '20'
      - run: npm ci
      - run: npm test

  deploy:
    needs: test
    runs-on: ubuntu-latest
    environment: staging
    steps:
      - uses: actions/checkout@v4
      
      - name: Configure AWS credentials
        uses: aws-actions/configure-aws-credentials@v4
        with:
          aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
          aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
          aws-region: eu-west-1

      - name: Login to ECR
        uses: aws-actions/amazon-ecr-login@v2

      - name: Build and push Docker image
        run: |
          docker build -t ${{ secrets.ECR_REGISTRY }}/diabetic-ai-api:${{ github.sha }} .
          docker push ${{ secrets.ECR_REGISTRY }}/diabetic-ai-api:${{ github.sha }}

      - name: Deploy to ECS Fargate
        run: |
          aws ecs update-service \
            --cluster diabetic-ai-cluster-staging \
            --service diabetic-ai-api \
            --force-new-deployment
```

This workflow is **identical** whether hosted under `seb/diabetic-ai-backend` or `diabetic-ai/diabetic-ai-backend`. No changes needed if/when you migrate to an org.

**Free tier usage note:** GitHub Actions gives 500 minutes/month free for private repos on a personal account. This is sufficient for Phase 1 (frequent builds, CI runs). If you exceed it, you can either:
- Upgrade GitHub plan (~$4/month for Pro)
- Move to an org (same cost)
- Self-host a GitHub Actions runner on your AWS EC2 (free, but more setup)

---

## 6. Final Recommendation Summary

| Question | Answer |
|----------|--------|
| Personal or Org for Phase 1? | **Personal account** |
| Reason | No human team members yet; free private repos; zero extra setup |
| Cost difference? | Personal = free. Org with private repos = $4+/month |
| CI/CD impact? | None — GitHub Actions works identically |
| Can we migrate to org later? | Yes — 5-minute process per repo, automatic redirects |
| When to migrate? | When hiring first human developer or at seed funding |

---

## Uncertainties & Flags

1. **If Seb wants to add an external security auditor or contractor in Phase 1** — they can be added as a repo collaborator on personal account (Settings → Collaborators). Full org not needed.
2. **Monorepo consideration** — the WEEK_1_PLAN.md notes a possible monorepo (shared TypeScript types). If using a monorepo, you only need one private repo, making the personal vs. org decision even less impactful.
3. **GitHub Copilot** — available on both personal and org plans with no difference.

---

**References:**
- Related: `workspace/docs/mvp-engineer/WEEK_1_PLAN.md` (GitHub Actions CI/CD plan)
- GitHub pricing: https://github.com/pricing
- GitHub repo transfer docs: https://docs.github.com/en/repositories/creating-and-managing-repositories/transferring-a-repository
