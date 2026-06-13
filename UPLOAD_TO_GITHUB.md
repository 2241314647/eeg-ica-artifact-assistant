# Upload to GitHub

If the automated upload is unavailable, authenticate GitHub CLI and run:

```bash
gh auth login -h github.com
gh repo create 2241314647/eeg-ica-artifact-assistant --public --description "Python ICA artifact assistant report tool for EEG/BCI preprocessing"
git remote add origin https://github.com/2241314647/eeg-ica-artifact-assistant.git
git push -u origin main
```

