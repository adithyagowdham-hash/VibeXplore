"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from app.models import UserRole, LocationType, ServiceType, BookingStatus


# User Schemas
class UserBase(BaseModel):
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(..., min_length=6, description="Password must be at least 6 characters")


class UserLogin(UserBase):
    password: str


class UserResponse(UserBase):
    id: int
    role: UserRole
    preferences: Optional[dict] = None
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: Optional[str] = None
    user_id: Optional[int] = None
    role: Optional[UserRole] = None


# Location Schemas
class LocationBase(BaseModel):
    name: str
    type: LocationType
    description: Optional[str] = None
    latitude: float
    longitude: float
    opening_hours: Optional[str] = None
    entry_fees: float = 0.0
    significance: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    image_url: Optional[str] = None


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[LocationType] = None
    description: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    opening_hours: Optional[str] = None
    entry_fees: Optional[float] = None
    significance: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    image_url: Optional[str] = None


class LocationResponse(LocationBase):
    id: int
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Itinerary Schemas
class ItineraryItemBase(BaseModel):
    location_id: int
    planned_time: Optional[datetime] = None
    sequence_order: int
    notes: Optional[str] = None


class ItineraryItemCreate(ItineraryItemBase):
    pass


class ItineraryItemResponse(ItineraryItemBase):
    id: int
    itinerary_id: int
    location: LocationResponse
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class ItineraryBase(BaseModel):
    title: str
    total_budget: float = 0.0


class ItineraryCreate(ItineraryBase):
    items: Optional[List[ItineraryItemCreate]] = []


class ItineraryUpdate(BaseModel):
    title: Optional[str] = None
    total_budget: Optional[float] = None


class ItineraryResponse(ItineraryBase):
    id: int
    user_id: int
    items: List[ItineraryItemResponse] = []
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Booking Schemas
class BookingBase(BaseModel):
    service_type: ServiceType
    service_name: str
    service_details: Optional[dict] = None
    total_amount: float
    booking_date: Optional[datetime] = None


class BookingCreate(BookingBase):
    pass


class BookingUpdate(BaseModel):
    status: Optional[BookingStatus] = None
    payment_ref: Optional[str] = None


class BookingResponse(BookingBase):
    id: int
    user_id: int
    status: BookingStatus
    payment_ref: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


# Search and Filter Schemas
class LocationFilter(BaseModel):
    type: Optional[LocationType] = None
    city: Optional[str] = None
    state: Optional[str] = None
    min_fee: Optional[float] = None
    max_fee: Optional[float] = None


# Route Planning Schemas
class RouteRequest(BaseModel):
    location_ids: List[int] = Field(..., min_length=2, description="At least 2 locations required")
    optimize: bool = True


class RouteResponse(BaseModel):
    locations: List[LocationResponse]
    total_distance: float  # in kilometers
    total_duration: float  # in minutes
    route_polyline: Optional[str] = None


# Budget Planning Schemas
class BudgetCategory(BaseModel):
    category: str
    estimated_cost: float
    actual_cost: float = 0.0


class BudgetPlan(BaseModel):
    itinerary_id: int
    categories: List[BudgetCategory]
    total_estimated: float
    total_actual: float = 0.0
    preference: str = Field(..., description="Budget preference: luxury or budget")