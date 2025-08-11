#!/bin/bash

# Agentic AI Playbook - GitHub Setup Script
# This script helps you set up the repository for GitHub upload

echo "🤖 Agentic AI Playbook - GitHub Setup Script"
echo "============================================="
echo ""

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Check if we're in the right directory
if [ ! -f "README.md" ] || [ ! -d "agent-examples" ]; then
    print_error "This script must be run from the agentic-ai-playbook root directory"
    exit 1
fi

print_info "Detected agentic-ai-playbook project structure"

# Check for git
if ! command -v git &> /dev/null; then
    print_error "Git is not installed. Please install Git and try again."
    exit 1
fi

print_status "Git is available"

# Initialize git repository if not already done
if [ ! -d ".git" ]; then
    print_info "Initializing Git repository..."
    git init
    print_status "Git repository initialized"
else
    print_info "Git repository already exists"
fi

# Check for .env file
if [ ! -f ".env" ]; then
    if [ -f ".env.example" ]; then
        print_info "Copying .env.example to .env..."
        cp .env.example .env
        print_warning "Please edit .env file with your API keys before committing"
    else
        print_error ".env.example not found"
    fi
else
    print_info ".env file already exists"
fi

# Add all files to git
print_info "Adding files to git..."
git add .

# Check if there are any changes to commit
if git diff --cached --exit-code > /dev/null; then
    print_warning "No changes to commit"
else
    print_info "Committing initial version..."
    git commit -m "Initial commit: Agentic AI Playbook with comprehensive examples and UI

- Added orchestrator-workers pattern implementation
- Created interactive Streamlit UI
- Included comprehensive documentation
- Added GitHub workflows and contributing guidelines
- Created extensive test suite
- Added demo script for easy testing"
    print_status "Initial commit created"
fi

# Ask for GitHub repository URL
echo ""
print_info "To upload to GitHub, you need to create a repository first:"
echo "1. Go to https://github.com/new"
echo "2. Create a new repository named 'agentic-ai-playbook'"
echo "3. Don't initialize with README (we already have one)"
echo ""

read -p "Enter your GitHub repository URL (e.g., https://github.com/yourusername/agentic-ai-playbook.git): " repo_url

if [ ! -z "$repo_url" ]; then
    print_info "Adding GitHub remote origin..."
    git remote remove origin 2>/dev/null || true  # Remove if exists
    git remote add origin "$repo_url"
    print_status "Remote origin added"
    
    # Ask if user wants to push
    read -p "Push to GitHub now? (y/N): " push_now
    if [[ $push_now =~ ^[Yy]$ ]]; then
        print_info "Pushing to GitHub..."
        
        # Try to push
        if git push -u origin main 2>/dev/null || git push -u origin master 2>/dev/null; then
            print_status "Successfully pushed to GitHub!"
        else
            print_warning "Push failed. You might need to authenticate with GitHub."
            print_info "Try running: git push -u origin main"
        fi
    else
        print_info "You can push later with: git push -u origin main"
    fi
else
    print_warning "No repository URL provided. You can add it later with:"
    echo "git remote add origin <your-repo-url>"
fi

echo ""
print_status "GitHub setup complete!"
echo ""
print_info "Next steps:"
echo "1. Edit .env with your API keys"
echo "2. Test the setup: python demo.py"
echo "3. Try the UI: streamlit run ui/app.py"
echo "4. Read the documentation in docs/"
echo "5. Share your repository with the community!"
echo ""
print_info "Repository structure:"
tree -L 2 2>/dev/null || find . -maxdepth 2 -type d | grep -E '^[^/]*(/[^/]*)?$' | sed 's|^\./||'
echo ""
echo "🎉 Happy building with Agentic AI! 🚀"
