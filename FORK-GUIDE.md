# Forking Guide: Polymarket Prediction System → Your GitHub Account

This guide walks through creating a fork of this audited codebase for the Polymarket_Canada project.

---

## Step 1: Create Fork on GitHub

### Via Web Interface (Recommended)

1. Go to: https://github.com/NavnoorBawa/polymarket-prediction-system
2. Click **Fork** button (top right)
3. Choose your GitHub account as destination
4. Click **Create fork**

**Result:** You'll have a copy at: `https://github.com/YOUR_USERNAME/polymarket-prediction-system`

### Via GitHub CLI

```bash
# If using gh CLI (recommended)
gh repo fork NavnoorBawa/polymarket-prediction-system --clone
```

---

## Step 2: Update Local Remote

Once fork is created, update your local repository to point to your fork:

```bash
# Remove old remote
git remote remove origin

# Add your fork as origin
git remote add origin https://github.com/YOUR_USERNAME/polymarket-prediction-system

# Verify
git remote -v
# Should show: origin pointing to YOUR_USERNAME/polymarket-prediction-system
```

---

## Step 3: Push Local Commits

Your local commits are ready to push (2 commits from audit):

```bash
# Push to your fork
git push origin master

# Verify commits are on GitHub
git log --oneline origin/master | head -5
```

**Commits being pushed:**
1. `audit: add code quality SST with findings and fix log`
2. `fix: code quality audit — magic numbers, exceptions, type hints, docstrings`

---

## Step 4: Create Polymarket_Canada Branch

For your Canadian market work, create a feature branch:

```bash
git checkout -b polymarket-canada/main

# Push new branch to your fork
git push origin polymarket-canada/main
```

---

## Step 5: Set Up Upstream (Optional but Recommended)

Keep connection to original repo for future updates:

```bash
# Add upstream remote
git remote add upstream https://github.com/NavnoorBawa/polymarket-prediction-system

# Verify
git remote -v
# Should show:
#   origin: YOUR_USERNAME/polymarket-prediction-system (your fork)
#   upstream: NavnoorBawa/polymarket-prediction-system (original)
```

**Staying synced with upstream:**
```bash
# When original repo gets updates
git fetch upstream
git merge upstream/master
git push origin master
```

---

## Step 6: Documentation Updates

Once forked, update these files to reflect your project:

### README.md
- Change title to: "Polymarket Canada - ML Prediction System"
- Update project description for Canadian market
- Add link to evaluation results
- Document your customizations

### EVALUATION-FOR-POLYMARKET-CANADA.md
- Update with your assessment results
- Document what parameters you changed
- Record performance metrics from testing

### New file: CUSTOMIZATIONS.md
```markdown
# Polymarket Canada Customizations

## Parameters Changed
- [ ] RSI thresholds: [specify]
- [ ] Signal weights: [specify]
- [ ] Kelly fraction: [specify]
- [ ] Fee rate: [specify]

## Market-Specific Adjustments
- [ ] API endpoints: [specify]
- [ ] Data sources: [specify]
- [ ] Risk parameters: [specify]

## Testing Results
- [ ] Backtest performance: [specify]
- [ ] Live market validation: [specify]
- [ ] Risk metrics: [specify]
```

---

## Quick Reference: Your Fork URL

After completing these steps, your repository will be at:

```
https://github.com/YOUR_USERNAME/polymarket-prediction-system
```

Clone your fork with:
```bash
git clone https://github.com/YOUR_USERNAME/polymarket-prediction-system
```

---

## Troubleshooting

### "Permission denied (publickey)"
- Ensure SSH key is set up: `ssh -T git@github.com`
- Or use HTTPS with token instead of SSH

### "fatal: not a git repository"
- Make sure you're in the polymarket-prediction-system directory
- Run: `git status`

### Fork doesn't show commits
- May take 30 seconds to sync
- Try refreshing your GitHub page
- Or check: `git push origin master` returns new commits

---

## After Forking: Next Steps

1. **Evaluation Phase**
   - Test with Canadian market data
   - Document results in EVALUATION-FOR-POLYMARKET-CANADA.md
   - Identify parameter adjustments needed

2. **Customization Phase**
   - Create polymarket-canada/main branch
   - Update constants for Canadian market
   - Document changes in CUSTOMIZATIONS.md

3. **Enhancement Phase**
   - Add database persistence
   - Implement real-time data
   - Integrate with your trading platform

4. **Deployment Phase**
   - Backtesting
   - Paper trading
   - Live deployment (if approved)

---

## GitHub CLI Alternative (Faster)

If you have `gh` CLI installed:

```bash
# One-step fork + clone
gh repo fork NavnoorBawa/polymarket-prediction-system --clone

# Your fork is now at origin
git push origin master

# Create feature branch
git checkout -b polymarket-canada/main
git push origin polymarket-canada/main
```

---

**Guide Updated:** 2026-03-04
**Status:** Ready for fork creation
