@echo off
setlocal enabledelayedexpansion

:: Agentic AI Playbook - GitHub Setup Script for Windows
:: This script helps you set up the repository for GitHub upload

echo 🤖 Agentic AI Playbook - GitHub Setup Script
echo =============================================
echo.

:: Check if we're in the right directory
if not exist "README.md" goto wrong_directory
if not exist "agent-examples" goto wrong_directory

echo ✅ Detected agentic-ai-playbook project structure

:: Check for git
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Git is not installed. Please install Git and try again.
    pause
    exit /b 1
)

echo ✅ Git is available

:: Initialize git repository if not already done
if not exist ".git" (
    echo ℹ️  Initializing Git repository...
    git init
    echo ✅ Git repository initialized
) else (
    echo ℹ️  Git repository already exists
)

:: Check for .env file
if not exist ".env" (
    if exist ".env.example" (
        echo ℹ️  Copying .env.example to .env...
        copy ".env.example" ".env" >nul
        echo ⚠️  Please edit .env file with your API keys before committing
    ) else (
        echo ❌ .env.example not found
    )
) else (
    echo ℹ️  .env file already exists
)

:: Add all files to git
echo ℹ️  Adding files to git...
git add .

:: Check if there are any changes to commit
git diff --cached --exit-code >nul 2>nul
if %errorlevel% equ 0 (
    echo ⚠️  No changes to commit
) else (
    echo ℹ️  Committing initial version...
    git commit -m "Initial commit: Agentic AI Playbook with comprehensive examples and UI

- Added orchestrator-workers pattern implementation  
- Created interactive Streamlit UI
- Included comprehensive documentation
- Added GitHub workflows and contributing guidelines
- Created extensive test suite
- Added demo script for easy testing"
    echo ✅ Initial commit created
)

:: Ask for GitHub repository URL
echo.
echo ℹ️  To upload to GitHub, you need to create a repository first:
echo 1. Go to https://github.com/new
echo 2. Create a new repository named 'agentic-ai-playbook'
echo 3. Don't initialize with README (we already have one)
echo.

set /p repo_url="Enter your GitHub repository URL (e.g., https://github.com/yourusername/agentic-ai-playbook.git): "

if not "!repo_url!"=="" (
    echo ℹ️  Adding GitHub remote origin...
    git remote remove origin >nul 2>nul
    git remote add origin "!repo_url!"
    echo ✅ Remote origin added
    
    :: Ask if user wants to push
    set /p push_now="Push to GitHub now? (y/N): "
    if /i "!push_now!"=="y" (
        echo ℹ️  Pushing to GitHub...
        
        :: Try to push
        git push -u origin main >nul 2>nul
        if !errorlevel! equ 0 (
            echo ✅ Successfully pushed to GitHub!
        ) else (
            git push -u origin master >nul 2>nul
            if !errorlevel! equ 0 (
                echo ✅ Successfully pushed to GitHub!
            ) else (
                echo ⚠️  Push failed. You might need to authenticate with GitHub.
                echo ℹ️  Try running: git push -u origin main
            )
        )
    ) else (
        echo ℹ️  You can push later with: git push -u origin main
    )
) else (
    echo ⚠️  No repository URL provided. You can add it later with:
    echo git remote add origin ^<your-repo-url^>
)

echo.
echo ✅ GitHub setup complete!
echo.
echo ℹ️  Next steps:
echo 1. Edit .env with your API keys
echo 2. Test the setup: python demo.py
echo 3. Try the UI: streamlit run ui/app.py
echo 4. Read the documentation in docs/
echo 5. Share your repository with the community!
echo.
echo ℹ️  Repository structure:
dir /b /ad
echo.
echo 🎉 Happy building with Agentic AI! 🚀
echo.

pause
exit /b 0

:wrong_directory
echo ❌ This script must be run from the agentic-ai-playbook root directory
pause
exit /b 1
