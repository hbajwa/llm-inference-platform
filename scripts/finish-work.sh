
#!/bin/bash

set -e

echo "================================"
echo "   LLM Platform - Save Progress"
echo "================================"

# Confirm we're inside a Git repository
git rev-parse --is-inside-work-tree > /dev/null

echo ""
echo "Current changes:"
git status --short

if [ -z "$(git status --porcelain)" ]; then
    echo "No changes to save. You're all caught up!"
    exit 0
fi

echo ""
echo "IMPORTANT: Check that no passwords, API keys, .env files,"
echo "or other sensitive information will be committed."

read -p "Continue and stage all changes? (y/n): " confirm

if [[ "$confirm" != "y" ]]; then
    echo "Cancelled. Nothing staged or committed."
    exit 0
fi

git add -A

echo ""
echo "Files staged:"
git diff --cached --stat

# Check staged changes
git diff --cached --check

read -p "Enter commit message: " message

if [ -z "$message" ]; then
    echo "Commit message cannot be empty."
    exit 1
fi

git commit -m "$message"

echo ""
echo "Pushing to GitHub..."

git push

echo ""
echo "================================"
echo "   SUCCESS - Progress Saved!"
echo "================================"
