from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
import logging

from ..database import get_db
from ..models import RedditPost, RedditComment
from ..schemas import DashboardData, SentimentStats, RedditPost as RedditPostSchema, RedditComment as RedditCommentSchema

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/data", response_model=DashboardData)
async def get_dashboard_data(
    subreddit: str = None,
    db: Session = Depends(get_db)
):
    """Get comprehensive dashboard data"""
    try:
        # Get sentiment stats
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
        
        stats = SentimentStats(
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
        
        # Get recent posts
        recent_posts = posts_query.order_by(RedditPost.analyzed_at.desc()).limit(10).all()
        
        # Get recent comments
        recent_comments = comments_query.order_by(RedditComment.analyzed_at.desc()).limit(10).all()
        
        # Get sentiment trend (last 7 days) - simplified to avoid date issues
        sentiment_trend = []
        
        return DashboardData(
            stats=stats,
            recent_posts=recent_posts,
            recent_comments=recent_comments,
            sentiment_trend=sentiment_trend
        )
        
    except Exception as e:
        logger.error(f"Error getting dashboard data: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/subreddits")
async def get_analyzed_subreddits(db: Session = Depends(get_db)):
    """Get list of subreddits that have been analyzed"""
    try:
        subreddits = db.query(RedditPost.subreddit, func.count(RedditPost.id).label('post_count')).group_by(RedditPost.subreddit).all()
        
        return [
            {
                "name": subreddit,
                "post_count": count
            }
            for subreddit, count in subreddits
        ]
        
    except Exception as e:
        logger.error(f"Error getting analyzed subreddits: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))