from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import logging

from ..database import get_db
from ..models import RedditPost, RedditComment
from ..schemas import SentimentStats

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/stats", response_model=SentimentStats)
async def get_sentiment_stats(
    subreddit: str = None,
    db: Session = Depends(get_db)
):
    """Get sentiment analysis statistics"""
    try:
        # Base queries
        posts_query = db.query(RedditPost)
        comments_query = db.query(RedditComment)
        
        if subreddit:
            posts_query = posts_query.filter(RedditPost.subreddit == subreddit)
            comments_query = comments_query.filter(RedditComment.subreddit == subreddit)
        
        # Count totals
        total_posts = posts_query.count()
        total_comments = comments_query.count()
        
        # Count by sentiment for posts
        positive_posts = posts_query.filter(RedditPost.sentiment == "positive").count()
        negative_posts = posts_query.filter(RedditPost.sentiment == "negative").count()
        neutral_posts = posts_query.filter(RedditPost.sentiment == "neutral").count()
        
        # Count by sentiment for comments
        positive_comments = comments_query.filter(RedditComment.sentiment == "positive").count()
        negative_comments = comments_query.filter(RedditComment.sentiment == "negative").count()
        neutral_comments = comments_query.filter(RedditComment.sentiment == "neutral").count()
        
        # Calculate average sentiment score
        avg_score_query = db.query(func.avg(RedditPost.sentiment_score))
        if subreddit:
            avg_score_query = avg_score_query.filter(RedditPost.subreddit == subreddit)
        
        avg_sentiment_score = avg_score_query.scalar() or 0.0
        
        return SentimentStats(
            total_posts=total_posts,
            total_comments=total_comments,
            positive_posts=positive_posts,
            negative_posts=negative_posts,
            neutral_posts=neutral_posts,
            positive_comments=positive_comments,
            negative_comments=negative_comments,
            neutral_comments=neutral_comments,
            avg_sentiment_score=round(avg_sentiment_score, 3)
        )
        
    except Exception as e:
        logger.error(f"Error getting sentiment stats: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/trend")
async def get_sentiment_trend(
    subreddit: str = None,
    days: int = 7,
    db: Session = Depends(get_db)
):
    """Get sentiment trend over time"""
    try:
        from datetime import datetime, timedelta
        
        # Calculate date range
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        # Base query
        query = db.query(RedditPost)
        if subreddit:
            query = query.filter(RedditPost.subreddit == subreddit)
        
        # Filter by date range
        query = query.filter(RedditPost.analyzed_at >= start_date)
        
        # Group by date and sentiment
        results = db.query(
            func.date(RedditPost.analyzed_at).label('date'),
            RedditPost.sentiment,
            func.count(RedditPost.id).label('count')
        ).filter(
            RedditPost.analyzed_at >= start_date
        )
        
        if subreddit:
            results = results.filter(RedditPost.subreddit == subreddit)
        
        results = results.group_by(
            func.date(RedditPost.analyzed_at),
            RedditPost.sentiment
        ).all()
        
        # Organize results by date
        trend_data = {}
        for result in results:
            date_str = result.date.strftime('%Y-%m-%d')
            if date_str not in trend_data:
                trend_data[date_str] = {'positive': 0, 'negative': 0, 'neutral': 0}
            trend_data[date_str][result.sentiment] = result.count
        
        # Convert to list format
        trend_list = []
        for date_str in sorted(trend_data.keys()):
            trend_list.append({
                'date': date_str,
                'positive': trend_data[date_str]['positive'],
                'negative': trend_data[date_str]['negative'],
                'neutral': trend_data[date_str]['neutral']
            })
        
        return trend_list
        
    except Exception as e:
        logger.error(f"Error getting sentiment trend: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/analyze-text")
async def analyze_text_sentiment(text: str):
    """Analyze sentiment of a single text"""
    try:
        from ..services.sentiment_service import SentimentService
        
        sentiment_service = SentimentService()
        sentiment, score = sentiment_service.analyze_text(text)
        
        return {
            "text": text,
            "sentiment": sentiment,
            "confidence_score": round(score, 3)
        }
        
    except Exception as e:
        logger.error(f"Error analyzing text sentiment: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))









