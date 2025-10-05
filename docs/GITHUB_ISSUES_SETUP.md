# Aurora Shield - GitHub Issues Setup Guide

This guide explains how to use the automated GitHub issues creation system.

## Overview

The project includes an automated system for creating modular, trackable GitHub issues that cover all development phases of Aurora Shield. This system:

1. Creates 22 comprehensive issues across 10 development phases
2. Automatically sets up labels and milestones
3. Tracks dependencies between issues
4. Provides clear acceptance criteria for each task

## Features Created

### Issues Created
- **22 modular issues** covering:
  - Core infrastructure & testing
  - Detection & mitigation enhancements
  - Auto-recovery & cloud integration
  - Monitoring & visualization
  - Gateway & edge protection
  - Testing & simulation
  - Documentation & examples
  - Deployment & DevOps
  - Security & performance
  - Community & maintenance

### Labels Automatically Created
- **Phase labels:** `phase:1` through `phase:10`
- **Priority labels:** `priority:critical`, `priority:high`, `priority:medium`, `priority:low`
- **Component labels:** `infrastructure`, `testing`, `feature`, `detection`, `mitigation`, `cloud`, etc.
- **Type labels:** `documentation`, `security`, `performance`, etc.

### Milestones Created
1. v1.0.0 - Core Infrastructure
2. v1.1.0 - Enhanced Detection
3. v1.2.0 - Cloud Integration
4. v1.3.0 - Monitoring & Analytics
5. v1.4.0 - Production Ready
6. v1.5.0 - Advanced Testing
7. v2.0.0 - Production Release

## How to Use

### Option 1: GitHub Actions Workflow (Recommended)

1. Navigate to your repository on GitHub
2. Go to **Actions** tab
3. Click on **"Create Aurora Shield Project Issues"** workflow
4. Click **"Run workflow"**
5. Select options:
   - Choose `dry_run: true` to preview without creating issues
   - Choose `dry_run: false` to actually create the issues
6. Click **"Run workflow"**

The workflow will:
- Install required dependencies (PyGithub)
- Create all labels and milestones
- Create all 22 issues with proper relationships
- Provide a summary of created issues

### Option 2: Run Locally

```powershell
# Install PyGithub
pip install PyGithub

# Set your GitHub token
$env:GITHUB_TOKEN="your_github_personal_access_token"

# Dry run (preview only)
$env:DRY_RUN="true"
python scripts/create_issues.py

# Actually create issues
$env:DRY_RUN="false"
python scripts/create_issues.py
```

### Getting a GitHub Personal Access Token

1. Go to GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Click "Generate new token (classic)"
3. Give it a name: "Aurora Shield Issues"
4. Select scopes:
   - `repo` (Full control of private repositories)
5. Click "Generate token"
6. Copy the token immediately (you won't see it again!)

## Issue Structure

Each issue includes:

### Header
- Clear, descriptive title
- Phase and priority labels

### Body Sections

#### 📋 Description
Brief overview of what needs to be done

#### 🎯 Goals
Bullet list of specific objectives

#### ✅ Acceptance Criteria
Checkboxes for measurable completion criteria

#### 🔗 Dependencies
Links to other issues that should be completed first

#### 📦 Deliverables
Specific files or features to be created

## Development Workflow

### 1. Start with Phase 1 Issues
Begin with issues tagged `phase:1`:
- CI/CD pipeline setup
- Unit tests
- Code quality tools

### 2. Follow Dependencies
Each issue lists its dependencies. Complete prerequisite issues first to avoid conflicts.

### 3. Create Feature Branches
```bash
# Create a branch for the issue
git checkout -b feature/issue-<number>-short-description

# Example:
git checkout -b feature/issue-1-ci-cd-setup
```

### 4. Work on One Issue at a Time
This minimizes merge conflicts since issues are designed to be modular.

### 5. Create Pull Requests
- Reference the issue number in PR: "Fixes #1"
- Check off completed acceptance criteria
- Request review from maintainers

### 6. Close Issues Automatically
When your PR is merged, GitHub will automatically close issues referenced with "Fixes #X" or "Closes #X"

## Avoiding Merge Conflicts

The issues are designed to minimize conflicts:

1. **Modular Design:** Each issue focuses on specific files/components
2. **Clear Boundaries:** Issues have well-defined scopes
3. **Dependency Tracking:** Dependencies are explicitly stated
4. **Phase-Based:** Work progresses logically through phases

### Best Practices

1. **Don't work on dependent issues in parallel**
   - Wait for prerequisite PRs to merge first

2. **Communicate in issue comments**
   - Mention if you're starting work on an issue
   - This prevents duplicate work

3. **Keep PRs focused**
   - One issue per PR
   - Don't add "extra" features

4. **Sync frequently**
   ```bash
   git fetch origin
   git rebase origin/main
   ```

## Progress Tracking

### View Overall Progress
- Go to **Projects** tab on GitHub
- Use the auto-generated project board
- Filter by milestone, label, or assignee

### View Phase Progress
Use label filters:
- `label:phase:1` for Phase 1 issues
- `label:priority:high` for high priority
- `label:good first issue` for newcomers

### Milestones
Check milestone progress:
- Go to **Issues** → **Milestones**
- See completion percentage for each version

## Customization

### Adding More Issues

Edit `scripts/create_issues.py` and add to the `ISSUES` list:

```python
{
    "title": "Your Issue Title",
    "body": """## 📋 Description
    Your description here
    
    ## 🎯 Goals
    - Goal 1
    - Goal 2
    
    ## ✅ Acceptance Criteria
    - [ ] Criterion 1
    - [ ] Criterion 2
    
    ## 🔗 Dependencies
    - #X (Previous issue)
    
    ## 📦 Deliverables
    - File 1
    - File 2
    """,
    "labels": ["feature", "priority:high"],
    "milestone": "v1.0.0 - Core Infrastructure"
}
```

Then run the script again to create the new issue.

### Modifying Labels

Edit the `required_labels` dictionary in `create_issues.py`:

```python
required_labels = {
    "your-label": "ff0000",  # Hex color code
}
```

## Troubleshooting

### "GITHUB_TOKEN not set"
- Ensure you've set the environment variable
- Check token has correct permissions

### "Permission denied"
- Token needs `repo` scope
- Check repository permissions

### "Label already exists"
- This is fine! The script will use existing labels
- You can delete and recreate if colors need updating

### Issues not appearing
- Check if dry_run was set to true
- Verify token permissions
- Check GitHub Actions logs for errors

## Next Steps

After creating issues:

1. **Review all issues** to familiarize yourself with the roadmap
2. **Set up your development environment** (Issue #1)
3. **Start with high-priority Phase 1 issues**
4. **Join discussions** in issue comments
5. **Track progress** using milestones and labels

## Support

- **Questions about issues:** Comment on the specific issue
- **General questions:** Open a new discussion
- **Bugs in the script:** Open an issue with label `automation`

---

Happy coding! 🚀 Let's build an awesome DDoS protection framework together!
