from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List, Optional
import logging

from ..database import get_db
from ..models import RedditPost, RedditComment, AnalysisSession
from ..schemas import RedditPost as RedditPostSchema, RedditComment as RedditCommentSchema, AnalysisSession as AnalysisSessionSchema
from ..services.reddit_service import RedditService
from ..services.sentiment_service import SentimentService
from ..utils.background_tasks import analyze_reddit_data_task

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/fetch-subreddit/{subreddit_name}")
async def fetch_subreddit_posts(
    subreddit_name: str,
    limit: int = 100,
    analyze_sentiment: bool = True,
    background_tasks: BackgroundTasks = None,
    db: Session = Depends(get_db)
):
    """Fetch posts from a specific subreddit and optionally analyze sentiment"""
    try:
        reddit_service = RedditService()
        posts_data = reddit_service.fetch_posts_from_subreddit(subreddit_name, limit)
        
        if not posts_data:
            raise HTTPException(status_code=404, detail=f"No posts found for subreddit r/{subreddit_name}")
        
        if analyze_sentiment:
            # Create analysis session
            session = AnalysisSession(
                subreddit=subreddit_name,
                posts_analyzed=len(posts_data),
                status="running"
            )
            db.add(session)
            db.commit()
            db.refresh(session)
            
            # Start background task for sentiment analysis
            if background_tasks:
                background_tasks.add_task(
                    analyze_reddit_data_task,
                    posts_data=posts_data,
                    comments_data=[],
                    session_id=session.id
                )
            
            return {
                "message": f"Started analyzing {len(posts_data)} posts from r/{subreddit_name}",
                "session_id": session.id,
                "posts_count": len(posts_data)
            }
        else:
            return {
                "message": f"Fetched {len(posts_data)} posts from r/{subreddit_name}",
                "posts": posts_data
            }
            
    except Exception as e:
        logger.error(f"Error fetching subreddit posts: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/search-keyword")
async def search_posts_by_keyword(
    keyword: str,
    subreddit: Optional[str] = None,
    limit: int = 100,
    analyze_sentiment: bool = True,
    background_tasks: BackgroundTasks = None,
    db: Session = Depends(get_db)
):
    """Search for posts containing a specific keyword"""
    try:
        reddit_service = RedditService()
        posts_data = reddit_service.search_posts_by_keyword(keyword, subreddit, limit)
        
        if not posts_data:
            raise HTTPException(status_code=404, detail=f"No posts found for keyword '{keyword}'")
        
        if analyze_sentiment:
            # Create analysis session
            session = AnalysisSession(
                keyword=keyword,
                subreddit=subreddit,
                posts_analyzed=len(posts_data),
                status="running"
            )
            db.add(session)
            db.commit()
            db.refresh(session)
            
            # Start background task for sentiment analysis
            if background_tasks:
                background_tasks.add_task(
                    analyze_reddit_data_task,
                    posts_data=posts_data,
                    comments_data=[],
                    session_id=session.id
                )
            
            return {
                "message": f"Started analyzing {len(posts_data)} posts for keyword '{keyword}'",
                "session_id": session.id,
                "posts_count": len(posts_data)
            }
        else:
            return {
                "message": f"Found {len(posts_data)} posts for keyword '{keyword}'",
                "posts": posts_data
            }
            
    except Exception as e:
        logger.error(f"Error searching posts: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/subreddit-info/{subreddit_name}")
async def get_subreddit_info(subreddit_name: str):
    """Get information about a subreddit"""
    try:
        reddit_service = RedditService()
        info = reddit_service.get_subreddit_info(subreddit_name)
        
        if not info:
            raise HTTPException(status_code=404, detail=f"Subreddit r/{subreddit_name} not found")
        
        return info
        
    except Exception as e:
        logger.error(f"Error getting subreddit info: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/posts", response_model=List[RedditPostSchema])
async def get_posts(
    subreddit: Optional[str] = None,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get analyzed posts from database"""
    try:
        query = db.query(RedditPost)
        
        if subreddit:
            query = query.filter(RedditPost.subreddit == subreddit)
        
        posts = query.order_by(RedditPost.analyzed_at.desc()).limit(limit).all()
        return posts
        
    except Exception as e:
        logger.error(f"Error getting posts: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/comments", response_model=List[RedditCommentSchema])
async def get_comments(
    subreddit: Optional[str] = None,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Get analyzed comments from database"""
    try:
        query = db.query(RedditComment)
        
        if subreddit:
            query = query.filter(RedditComment.subreddit == subreddit)
        
        comments = query.order_by(RedditComment.analyzed_at.desc()).limit(limit).all()
        return comments
        
    except Exception as e:
        logger.error(f"Error getting comments: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/sessions", response_model=List[AnalysisSessionSchema])
async def get_analysis_sessions(
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """Get analysis sessions"""
    try:
        sessions = db.query(AnalysisSession).order_by(AnalysisSession.started_at.desc()).limit(limit).all()
        return sessions
        
    except Exception as e:
        logger.error(f"Error getting analysis sessions: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))









