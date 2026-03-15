from sqlalchemy import Column, Integer, String, Text
from .database import Base

class Chunk(Base):
    __tablename__ = "chunks"

    id = Column(Integer, primary_key=True, index=True)
    topic = Column(String)
    text = Column(Text)

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    question = Column(Text)
    answer = Column(String)
    difficulty = Column(String)