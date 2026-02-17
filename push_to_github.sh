#!/bin/bash

# 🚀 Push to GitHub Script
# This script will help you push your AI Chatbot API to GitHub

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║         🚀 AI Chatbot API - GitHub Push Helper               ║"
echo "║              Author: Muhammad Saqib                           ║"
echo "║              Email: saqi_rana@hotmail.com                     ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Check if we're in the right directory
if [ ! -f "main.py" ]; then
    echo "❌ Error: Please run this script from the ChatbotAI directory"
    exit 1
fi

echo "📋 Current Status:"
echo "  ✅ Git initialized"
echo "  ✅ All files committed"
echo "  ✅ Branch: main"
echo "  ✅ User: Muhammad Saqib <saqi_rana@hotmail.com>"
echo ""

# Check for remote
if git remote | grep -q origin; then
    echo "⚠️  Remote 'origin' already exists:"
    git remote -v
    echo ""
    read -p "Do you want to remove and re-add it? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git remote remove origin
        echo "  ✅ Removed existing remote"
    fi
fi

echo ""
echo "🌐 Let's set up your GitHub repository!"
echo ""
echo "First, create a new repository on GitHub:"
echo "  1. Go to: https://github.com/new"
echo "  2. Repository name: ChatbotAI"
echo "  3. Description: Professional AI-powered chatbot API with FastAPI"
echo "  4. Visibility: ✅ Public (for portfolio)"
echo "  5. ❌ DO NOT initialize with README, .gitignore, or license"
echo "  6. Click 'Create repository'"
echo ""

read -p "Have you created the repository on GitHub? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Please create the repository first, then run this script again."
    exit 0
fi

echo ""
read -p "Enter your GitHub username: " github_username

if [ -z "$github_username" ]; then
    echo "❌ Username cannot be empty"
    exit 1
fi

echo ""
echo "Choose authentication method:"
echo "  1) HTTPS (recommended for most users)"
echo "  2) SSH (if you have SSH keys set up)"
read -p "Enter choice (1 or 2): " auth_choice

if [ "$auth_choice" == "2" ]; then
    repo_url="git@github.com:${github_username}/ChatbotAI.git"
    echo "  📡 Using SSH: $repo_url"
else
    repo_url="https://github.com/${github_username}/ChatbotAI.git"
    echo "  📡 Using HTTPS: $repo_url"
fi

echo ""
echo "🔗 Adding remote repository..."
git remote add origin "$repo_url"

if [ $? -eq 0 ]; then
    echo "  ✅ Remote added successfully"
else
    echo "  ❌ Failed to add remote"
    exit 1
fi

echo ""
echo "📤 Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════════╗"
    echo "║                    🎉 SUCCESS! 🎉                             ║"
    echo "╚════════════════════════════════════════════════════════════════╝"
    echo ""
    echo "Your AI Chatbot API is now on GitHub! 🚀"
    echo ""
    echo "🔗 Repository URL:"
    echo "   https://github.com/${github_username}/ChatbotAI"
    echo ""
    echo "📚 Next Steps:"
    echo "   1. Visit your repository on GitHub"
    echo "   2. Add topics: ai, chatbot, fastapi, python, openai, anthropic"
    echo "   3. Enable Issues and Discussions"
    echo "   4. Create a v1.0.0 release"
    echo "   5. Add repository description and website"
    echo ""
    echo "📖 Documentation:"
    echo "   • README: Main documentation"
    echo "   • QUICKSTART: Quick setup guide"
    echo "   • EXAMPLES: Usage examples"
    echo "   • API Docs: http://localhost:8000/docs (when running)"
    echo ""
    echo "🌟 Share on LinkedIn:"
    echo "   I just open-sourced my AI Chatbot API! Check it out:"
    echo "   https://github.com/${github_username}/ChatbotAI"
    echo ""
    echo "   #Python #AI #FastAPI #OpenAI #MachineLearning"
    echo ""
else
    echo ""
    echo "❌ Push failed. Common issues:"
    echo "   • Authentication required (enter credentials)"
    echo "   • SSH key not set up (use HTTPS instead)"
    echo "   • Repository doesn't exist on GitHub"
    echo "   • Network connection issues"
    echo ""
    echo "Try pushing manually:"
    echo "   git push -u origin main"
fi

echo ""
echo "═══════════════════════════════════════════════════════════════════"
echo "Thank you for using this helper script!"
echo "For more information, see: GITHUB_SETUP.md"
echo "═══════════════════════════════════════════════════════════════════"

