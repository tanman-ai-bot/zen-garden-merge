from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from app.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Game progress
    level = Column(Integer, default=1)
    xp = Column(Integer, default=0)
    soft_currency = Column(Integer, default=100)  # Water/sun
    hard_currency = Column(Integer, default=10)   # Gems

class Plant(Base):
    __tablename__ = "plants"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    plant_type = Column(String)  # seed, seedling, flower, rare_flower
    tier = Column(Integer)  # 1, 2, 3, 4
    position_x = Column(Integer)
    position_y = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class GardenDecoration(Base):
    __tablename__ = "garden_decorations"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    decor_type = Column(String)  # bench, lantern, path
    position_x = Column(Integer)
    position_y = Column(Integer)

class Friendship(Base):
    __tablename__ = "friendships"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    friend_id = Column(Integer, ForeignKey("users.id"))
    status = Column(String, default="pending")  # pending, accepted
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Gift(Base):
    __tablename__ = "gifts"
    
    id = Column(Integer, primary_key=True)
    sender_id = Column(Integer, ForeignKey("users.id"))
    receiver_id = Column(Integer, ForeignKey("users.id"))
    gift_type = Column(String)  # water, fertilizer, seed
    status = Column(String, default="unclaimed")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
