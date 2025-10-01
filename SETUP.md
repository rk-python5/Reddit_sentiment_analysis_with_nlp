# Quick Setup Guide

## 🚀 Quick Start (5 minutes)

### 1. Get Reddit API Credentials
1. Visit [Reddit App Preferences](https://www.reddit.com/prefs/apps)
2. Click "Create App" → Choose "script"
3. Copy your Client ID and Secret

### 2. Configure Environment
```bash
cp env.example .env
# Edit .env with your Reddit credentials
```

### 3. Start the Application
```bash
docker-compose up --build
```

### 4. Access the Dashboard
- **Frontend**: http://localhost:3000
- **API Docs**: http://localhost:8000/docs

## 🎯 First Analysis

1. Go to the **Analysis** page
2. Select "Subreddit" analysis
3. Enter a subreddit name (e.g., "python")
4. Click "Start Analysis"
5. View results on the **Dashboard**

## 🔧 Troubleshooting

### Reddit API Issues
- Ensure your Reddit app is set to "script" type
- Check that Client ID and Secret are correct
- Verify Reddit account is not restricted

### Docker Issues
```bash
# Clean up and restart
docker-compose down -v
docker-compose up --build
```

### Memory Issues
- Ensure at least 2GB RAM available
- Close other applications if needed

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the API documentation at http://localhost:8000/docs
- Try analyzing different subreddits and keywords
- Check out the sentiment trends and statistics

---

**Need help?** Check the troubleshooting section in the main README or create an issue.









