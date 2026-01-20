import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from models.article_comment_onetomany import Base
from models.article_comment_onetomany import Article, Comment


load_dotenv()
DB_USER = os.getenv("DB_USER", "your_db_user")
DB_PASS = os.getenv("DB_PASS", "your_db_password")
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@localhost/fastapi_week4"

engine = create_engine(DATABASE_URL)

Base.metadata.create_all(engine)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def populate_sample_data():

    session = SessionLocal()

    article = Article(title="Sample Article")

    comment1 = Comment(content="I agree completely!")
    comment2 = Comment(content="I absolutely disagree!")

    article.comments = [comment1, comment2]

    session.add(article)
    session.commit()
    session.close()


def query_article_and_comments():
    session = SessionLocal()
    article = session.query(Article).first()
    if article:
        print(f"Article ID: {article.id}")
        print(f"Number of comments: {len(article.comments)}")
        for comment in article.comments:
            print(f"Comment ID: {comment.id}")
    else:
        print("No articles found.")
    session.close()


if __name__ == "__main__":
    populate_sample_data()
    query_article_and_comments()