#!/bin/bash

echo "Setting up GitHub repository for CrickHero project"

# Check if git is initialized
if ! git rev-parse --git-dir > /dev/null 2>&1; then
    echo "Initializing git repository..."
    git init
    git config user.email "ganesh@example.com"
    git config user.name "Ganesh"
fi

# Add all files
echo "Adding all files to git..."
git add .

# Commit if there are changes
if ! git diff --cached --quiet; then
    echo "Making initial commit..."
    git commit -m "Initial commit"
else
    echo "No changes to commit"
fi

echo ""
echo "Next steps:"
echo "1. Create a new repository on GitHub named 'crickhero'"
echo "2. Copy the repository URL (e.g., https://github.com/your-username/crickhero.git)"
echo "3. Run: git remote add origin YOUR_REPO_URL"
echo "4. Run: git push -u origin main"
echo ""
echo "Your project is ready for deployment on Vercel or Render!"