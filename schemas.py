from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    owner_id: Optional[int]=None
    title: Optional[str]=None
    date_start: Optional[Any]=None
    location: Optional[str]=None
    budget_total: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadEvents(BaseModel):
    owner_id: Optional[int]=None
    title: Optional[str]=None
    date_start: Optional[Any]=None
    location: Optional[str]=None
    budget_total: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class EventCollaborators(BaseModel):
    event_id: int
    user_id: int
    role: Optional[str]=None
    invited_at: Optional[Any]=None


class ReadEventCollaborators(BaseModel):
    event_id: int
    user_id: int
    role: Optional[str]=None
    invited_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Guests(BaseModel):
    event_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    rsvp_status: Optional[str]=None
    dietary_restrictions: Optional[str]=None
    plus_one_count: Optional[int]=None
    is_family: Optional[int]=None


class ReadGuests(BaseModel):
    event_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    rsvp_status: Optional[str]=None
    dietary_restrictions: Optional[str]=None
    plus_one_count: Optional[int]=None
    is_family: Optional[int]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    event_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTasks(BaseModel):
    event_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vendors(BaseModel):
    event_id: Optional[int]=None
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    service_type: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    contract_url: Optional[str]=None


class ReadVendors(BaseModel):
    event_id: Optional[int]=None
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    service_type: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    contract_url: Optional[str]=None
    class Config:
        from_attributes = True


class BudgetItems(BaseModel):
    event_id: Optional[int]=None
    vendor_id: Optional[int]=None
    category: Optional[str]=None
    description: Optional[str]=None
    estimated_cost: Optional[float]=None
    actual_cost: Optional[float]=None
    is_paid: Optional[int]=None


class ReadBudgetItems(BaseModel):
    event_id: Optional[int]=None
    vendor_id: Optional[int]=None
    category: Optional[str]=None
    description: Optional[str]=None
    estimated_cost: Optional[float]=None
    actual_cost: Optional[float]=None
    is_paid: Optional[int]=None
    class Config:
        from_attributes = True




class PostEvents(BaseModel):
    owner_id: Optional[int]=None
    title: Optional[str]=None
    date_start: Optional[str]=None
    location: Optional[str]=None
    budget_total: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVendors(BaseModel):
    event_id: Optional[int]=None
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    service_type: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    contract_url: Optional[str]=None

    class Config:
        from_attributes = True



class PutVendorsId(BaseModel):
    id: Optional[int]=None
    event_id: Optional[int]=None
    company_name: Optional[str]=None
    contact_name: Optional[str]=None
    service_type: Optional[str]=None
    email: Optional[str]=None
    phone: Optional[str]=None
    contract_url: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostGuests(BaseModel):
    event_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    rsvp_status: Optional[str]=None
    dietary_restrictions: Optional[str]=None
    plus_one_count: Optional[int]=None
    is_family: Optional[int]=None

    class Config:
        from_attributes = True



class PutGuestsId(BaseModel):
    id: Optional[int]=None
    event_id: Optional[int]=None
    full_name: Optional[str]=None
    email: Optional[str]=None
    rsvp_status: Optional[str]=None
    dietary_restrictions: Optional[str]=None
    plus_one_count: Optional[int]=None
    is_family: Optional[int]=None

    class Config:
        from_attributes = True



class PostEventCollaborators(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    role: Optional[str]=None
    invited_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    event_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    title: Optional[str]=None
    date_start: Optional[str]=None
    location: Optional[str]=None
    budget_total: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBudgetItems(BaseModel):
    event_id: Optional[int]=None
    vendor_id: Optional[int]=None
    category: Optional[str]=None
    description: Optional[str]=None
    estimated_cost: Optional[Any]=None
    actual_cost: Optional[Any]=None
    is_paid: Optional[int]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    event_id: Optional[int]=None
    assigned_user_id: Optional[int]=None
    title: Optional[str]=None
    due_date: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBudgetItemsId(BaseModel):
    id: Optional[int]=None
    event_id: Optional[int]=None
    vendor_id: Optional[int]=None
    category: Optional[str]=None
    description: Optional[str]=None
    estimated_cost: Optional[Any]=None
    actual_cost: Optional[Any]=None
    is_paid: Optional[int]=None

    class Config:
        from_attributes = True



class PutEventCollaboratorsEventId(BaseModel):
    event_id: Optional[int]=None
    user_id: Optional[int]=None
    role: Optional[str]=None
    invited_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetVendorsIdQueryParams(BaseModel):
    """Query parameter validation for get_vendors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventCollaboratorsEventIdQueryParams(BaseModel):
    """Query parameter validation for get_event_collaborators_event_id"""
    event_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGuestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_guests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVendorsIdQueryParams(BaseModel):
    """Query parameter validation for delete_vendors_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTasksIdQueryParams(BaseModel):
    """Query parameter validation for get_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGuestsIdQueryParams(BaseModel):
    """Query parameter validation for get_guests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBudgetItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_budget_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTasksIdQueryParams(BaseModel):
    """Query parameter validation for delete_tasks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBudgetItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_budget_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventCollaboratorsEventIdQueryParams(BaseModel):
    """Query parameter validation for delete_event_collaborators_event_id"""
    event_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
