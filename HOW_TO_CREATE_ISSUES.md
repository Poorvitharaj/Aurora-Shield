# How to Create GitHub Issues from YAML

This guide shows you how to manually create all 22 issues from the `issues.yaml` file after pushing to GitHub.

## Quick Method: Using GitHub CLI

The fastest way is to use GitHub CLI (`gh`). Here's how:

### 1. Install GitHub CLI (if not already installed)

**Windows (using winget):**
```powershell
winget install --id GitHub.cli
```

**Or download from:** https://cli.github.com/

### 2. Authenticate GitHub CLI

```powershell
gh auth login
```

Follow the prompts to authenticate.

### 3. Run the Script

I've created a PowerShell script that reads `issues.yaml` and creates all issues automatically:

```powershell
# Run this from your repository root
.\create-issues-from-yaml.ps1
```

## Alternative: Manual Creation

If you prefer to create issues manually through the GitHub web interface:

### Step 1: Create Labels

Go to: `https://github.com/Anorak001/Aurora-Shield/labels`

Create each label from the `labels` section in `issues.yaml`. For example:
- Name: `infrastructure`, Color: `0366d6`
- Name: `testing`, Color: `d4c5f9`
- etc.

### Step 2: Create Milestones

Go to: `https://github.com/Anorak001/Aurora-Shield/milestones`

Create each milestone from the `milestones` section:
- Title: "v1.0.0 - Core Infrastructure"
- Description: "Basic infrastructure, testing, and CI/CD setup"
- etc.

### Step 3: Create Issues

Go to: `https://github.com/Anorak001/Aurora-Shield/issues/new`

For each issue in `issues.yaml`:
1. Copy the title
2. Copy the body content
3. Select the labels
4. Select the milestone
5. Click "Submit new issue"

Repeat for all 22 issues.

## What Gets Created

✅ **Labels:** 30+ labels for organization (priority, phase, component)  
✅ **Milestones:** 7 milestones for version tracking  
✅ **Issues:** 22 detailed, modular issues with clear acceptance criteria

## After Creating Issues

1. Review all issues to familiarize yourself with the roadmap
2. Start with high-priority Phase 1 issues (#1, #2)
3. Assign issues to yourself or team members
4. Track progress using Projects or Milestones view

## Need Help?

- Check the `issues.yaml` file for all issue content
- Review `PROGRESS.md` for project status
- See `docs/GITHUB_ISSUES_SETUP.md` for more details

---

**Note:** The PowerShell script below makes this process automatic!
