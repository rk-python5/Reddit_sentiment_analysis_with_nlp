from sqlalchemy.orm import Session
from datetime import datetime
import logging

from ..database import SessionLocal
from ..models import RedditPost, RedditComment, AnalysisSession
from ..services.sentiment_service import SentimentService

logger = logging.getLogger(__name__)

def analyze_reddit_data_task(posts_data: list, comments_data: list, session_id: int):
    """Background task to analyze Reddit data sentiment"""
    db = SessionLocal()
    try:
        # Get the analysis session
        session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
        if not session:
            logger.error(f"Analysis session {session_id} not found")
            return
        
        # Initialize sentiment service
        sentiment_service = SentimentService()
        
        # Analyze posts
        posts_analyzed = 0
        for post_data in posts_data:
            try:
                # Check if post already exists
                existing_post = db.query(RedditPost).filter(RedditPost.reddit_id == post_data["reddit_id"]).first()
                if existing_post:
                    continue
                
                # Analyze sentiment
                sentiment, score = sentiment_service.analyze_text(
                    f"{post_data['title']} {post_data['content']}"
                )
                
                # Create post record
                post = RedditPost(
                    reddit_id=post_data["reddit_id"],
                    title=post_data["title"],
                    content=post_data["content"],
                    author=post_data["author"],
                    subreddit=post_data["subreddit"],
                    url=post_data["url"],
                    score=post_data["score"],
                    num_comments=post_data["num_comments"],
                    created_utc=post_data["created_utc"],
                    sentiment=sentiment,
                    sentiment_score=score,
                    is_self_post=post_data.get("is_self_post", False)
                )
                
                db.add(post)
                posts_analyzed += 1
                
            except Exception as e:
                logger.error(f"Error analyzing post {post_data.get('reddit_id', 'unknown')}: {str(e)}")
                continue
        
        # Analyze comments
        comments_analyzed = 0
        for comment_data in comments_data:
            try:
                # Check if comment already exists
                existing_comment = db.query(RedditComment).filter(RedditComment.reddit_id == comment_data["reddit_id"]).first()
                if existing_comment:
                    continue
                
                # Analyze sentiment
                sentiment, score = sentiment_service.analyze_text(comment_data["content"])
                
                # Create comment record
                comment = RedditComment(
                    reddit_id=comment_data["reddit_id"],
                    content=comment_data["content"],
                    author=comment_data["author"],
                    subreddit=comment_data["subreddit"],
                    post_id=comment_data["post_id"],
                    score=comment_data["score"],
                    created_utc=comment_data["created_utc"],
                    sentiment=sentiment,
                    sentiment_score=score
                )
                
                db.add(comment)
                comments_analyzed += 1
                
            except Exception as e:
                logger.error(f"Error analyzing comment {comment_data.get('reddit_id', 'unknown')}: {str(e)}")
                continue
        
        # Update analysis session
        session.posts_analyzed = posts_analyzed
        session.comments_analyzed = comments_analyzed
        session.completed_at = datetime.utcnow()
        session.status = "completed"
        
        db.commit()
        
        logger.info(f"Analysis session {session_id} completed: {posts_analyzed} posts, {comments_analyzed} comments analyzed")
        
    except Exception as e:
        logger.error(f"Error in background analysis task: {str(e)}")
        # Update session status to failed
        try:
            session = db.query(AnalysisSession).filter(AnalysisSession.id == session_id).first()
            if session:
                session.status = "failed"
                session.completed_at = datetime.utcnow()
                db.commit()
        except Exception as update_error:
            logger.error(f"Error updating failed session: {str(update_error)}")
    finally:
        db.close()

def schedule_periodic_analysis():
    """Schedule periodic Reddit data analysis"""
    # This would typically be implemented with Celery or APScheduler
    # For now, we'll create a simple function that can be called periodically
    pass









