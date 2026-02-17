# 🚀 Quick Command Reference

## Push to GitHub (Easiest Way)

```bash
./push_to_github.sh
```

## Manual Push to GitHub

1. **Create GitHub repo** at https://github.com/new
   - Name: `ChatbotAI`
   - Visibility: Public
   - Don't initialize with anything

2. **Push your code:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/ChatbotAI.git
   git push -u origin main
   ```

## Test Locally

```bash
# Activate virtual environment
source .venv/bin/activate

# Run the server
python main.py

# Visit: http://localhost:8000/docs
```

## Quick Test

```bash
curl -X POST "http://localhost:8000/api/v1/chat" \
  -H "Content-Type: application/json" \
  -d '{"messages": [{"role": "user", "content": "Hello!"}]}'
```

## View Documentation

- **Main docs**: `cat README.md`
- **Quick start**: `cat QUICKSTART.md`
- **Examples**: `cat EXAMPLES.md`
- **GitHub setup**: `cat GITHUB_SETUP.md`
- **Project summary**: `cat PROJECT_SUMMARY.md`

## Project Info

- **Author**: Muhammad Saqib
- **Email**: saqi_rana@hotmail.com
- **Location**: `/home/saqib/Projects/ChatbotAI`
- **Git Status**: Ready to push
- **Branch**: main

---

**Ready to showcase your work? Run `./push_to_github.sh` now! 🚀**

