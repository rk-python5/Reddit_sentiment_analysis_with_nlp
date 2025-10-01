#!/bin/bash

echo "🚀 Starting Reddit Sentiment Analysis Bot..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    echo "📝 Please copy env.example to .env and add your Reddit API credentials:"
    echo "   cp env.example .env"
    echo "   nano .env"
    exit 1
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running!"
    echo "🐳 Please start Docker Desktop and try again."
    exit 1
fi

echo "✅ Environment check passed"
echo "🔧 Building and starting services..."

# Start the services
docker-compose up --build

echo "🎉 Application started!"
echo "📊 Dashboard: http://localhost:3000"
echo "📚 API Docs: http://localhost:8000/docs"









