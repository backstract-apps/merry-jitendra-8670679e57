from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def post_events(db: Session, raw_data: schemas.PostEvents):
    owner_id: int = raw_data.owner_id
    title: str = raw_data.title
    date_start: str = raw_data.date_start
    location: str = raw_data.location
    budget_total: float = raw_data.budget_total
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "location": location,
        "owner_id": owner_id,
        "created_at": created_at,
        "date_start": date_start,
        "budget_total": budget_total,
    }
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_inserted_record": events_inserted_record},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_vendors(db: Session):

    query = db.query(models.Vendors)

    vendors_all = query.all()
    vendors_all = (
        [new_data.to_dict() for new_data in vendors_all] if vendors_all else vendors_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_all": vendors_all},
    }
    return res


async def get_vendors_id(db: Session, id: int):

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))

    vendors_one = query.first()

    vendors_one = (
        (
            vendors_one.to_dict()
            if hasattr(vendors_one, "to_dict")
            else vars(vendors_one)
        )
        if vendors_one
        else vendors_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_one": vendors_one},
    }
    return res


async def post_vendors(db: Session, raw_data: schemas.PostVendors):
    event_id: int = raw_data.event_id
    company_name: str = raw_data.company_name
    contact_name: str = raw_data.contact_name
    service_type: str = raw_data.service_type
    email: str = raw_data.email
    phone: str = raw_data.phone
    contract_url: str = raw_data.contract_url

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "event_id": event_id,
        "company_name": company_name,
        "contact_name": contact_name,
        "contract_url": contract_url,
        "service_type": service_type,
    }
    new_vendors = models.Vendors(**record_to_be_added)
    db.add(new_vendors)
    db.commit()
    db.refresh(new_vendors)
    vendors_inserted_record = new_vendors.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_inserted_record": vendors_inserted_record},
    }
    return res


async def put_vendors_id(db: Session, raw_data: schemas.PutVendorsId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    company_name: str = raw_data.company_name
    contact_name: str = raw_data.contact_name
    service_type: str = raw_data.service_type
    email: str = raw_data.email
    phone: str = raw_data.phone
    contract_url: str = raw_data.contract_url

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))
    vendors_edited_record = query.first()

    if vendors_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "event_id": event_id,
            "company_name": company_name,
            "contact_name": contact_name,
            "contract_url": contract_url,
            "service_type": service_type,
        }.items():
            setattr(vendors_edited_record, key, value)

        db.commit()
        db.refresh(vendors_edited_record)

        vendors_edited_record = (
            vendors_edited_record.to_dict()
            if hasattr(vendors_edited_record, "to_dict")
            else vars(vendors_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_edited_record": vendors_edited_record},
    }
    return res


async def get_event_collaborators_event_id(db: Session, event_id: int):

    query = db.query(models.EventCollaborators)
    query = query.filter(and_(models.EventCollaborators.event_id == event_id))

    event_collaborators_one = query.first()

    event_collaborators_one = (
        (
            event_collaborators_one.to_dict()
            if hasattr(event_collaborators_one, "to_dict")
            else vars(event_collaborators_one)
        )
        if event_collaborators_one
        else event_collaborators_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_collaborators_one": event_collaborators_one},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "status": status,
        "full_name": full_name,
        "created_at": created_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "full_name": full_name,
            "created_at": created_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_guests(db: Session):

    query = db.query(models.Guests)

    guests_all = query.all()
    guests_all = (
        [new_data.to_dict() for new_data in guests_all] if guests_all else guests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"guests_all": guests_all},
    }
    return res


async def post_guests(db: Session, raw_data: schemas.PostGuests):
    event_id: int = raw_data.event_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    rsvp_status: str = raw_data.rsvp_status
    dietary_restrictions: str = raw_data.dietary_restrictions
    plus_one_count: int = raw_data.plus_one_count
    is_family: int = raw_data.is_family

    record_to_be_added = {
        "email": email,
        "event_id": event_id,
        "full_name": full_name,
        "is_family": is_family,
        "rsvp_status": rsvp_status,
        "plus_one_count": plus_one_count,
        "dietary_restrictions": dietary_restrictions,
    }
    new_guests = models.Guests(**record_to_be_added)
    db.add(new_guests)
    db.commit()
    db.refresh(new_guests)
    guests_inserted_record = new_guests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"guests_inserted_record": guests_inserted_record},
    }
    return res


async def put_guests_id(db: Session, raw_data: schemas.PutGuestsId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    full_name: str = raw_data.full_name
    email: str = raw_data.email
    rsvp_status: str = raw_data.rsvp_status
    dietary_restrictions: str = raw_data.dietary_restrictions
    plus_one_count: int = raw_data.plus_one_count
    is_family: int = raw_data.is_family

    query = db.query(models.Guests)
    query = query.filter(and_(models.Guests.id == id))
    guests_edited_record = query.first()

    if guests_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "event_id": event_id,
            "full_name": full_name,
            "is_family": is_family,
            "rsvp_status": rsvp_status,
            "plus_one_count": plus_one_count,
            "dietary_restrictions": dietary_restrictions,
        }.items():
            setattr(guests_edited_record, key, value)

        db.commit()
        db.refresh(guests_edited_record)

        guests_edited_record = (
            guests_edited_record.to_dict()
            if hasattr(guests_edited_record, "to_dict")
            else vars(guests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"guests_edited_record": guests_edited_record},
    }
    return res


async def delete_guests_id(db: Session, id: int):

    query = db.query(models.Guests)
    query = query.filter(and_(models.Guests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        guests_deleted = record_to_delete.to_dict()
    else:
        guests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"guests_deleted": guests_deleted},
    }
    return res


async def get_event_collaborators(db: Session):

    query = db.query(models.EventCollaborators)

    event_collaborators_all = query.all()
    event_collaborators_all = (
        [new_data.to_dict() for new_data in event_collaborators_all]
        if event_collaborators_all
        else event_collaborators_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_collaborators_all": event_collaborators_all},
    }
    return res


async def post_event_collaborators(
    db: Session, raw_data: schemas.PostEventCollaborators
):
    event_id: int = raw_data.event_id
    user_id: int = raw_data.user_id
    role: str = raw_data.role
    invited_at: str = convert_to_datetime(raw_data.invited_at)

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "event_id": event_id,
        "invited_at": invited_at,
    }
    new_event_collaborators = models.EventCollaborators(**record_to_be_added)
    db.add(new_event_collaborators)
    db.commit()
    db.refresh(new_event_collaborators)
    event_collaborators_inserted_record = new_event_collaborators.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "event_collaborators_inserted_record": event_collaborators_inserted_record
        },
    }
    return res


async def delete_vendors_id(db: Session, id: int):

    query = db.query(models.Vendors)
    query = query.filter(and_(models.Vendors.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vendors_deleted = record_to_delete.to_dict()
    else:
        vendors_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vendors_deleted": vendors_deleted},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_one": events_one},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    event_id: int = raw_data.event_id
    assigned_user_id: int = raw_data.assigned_user_id
    title: str = raw_data.title
    due_date: str = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    priority: str = raw_data.priority
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "due_date": due_date,
        "event_id": event_id,
        "priority": priority,
        "created_at": created_at,
        "assigned_user_id": assigned_user_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def get_guests_id(db: Session, id: int):

    query = db.query(models.Guests)
    query = query.filter(and_(models.Guests.id == id))

    guests_one = query.first()

    guests_one = (
        (guests_one.to_dict() if hasattr(guests_one, "to_dict") else vars(guests_one))
        if guests_one
        else guests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"guests_one": guests_one},
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    title: str = raw_data.title
    date_start: str = raw_data.date_start
    location: str = raw_data.location
    budget_total: float = raw_data.budget_total
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "location": location,
            "owner_id": owner_id,
            "created_at": created_at,
            "date_start": date_start,
            "budget_total": budget_total,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_edited_record": events_edited_record},
    }
    return res


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_deleted": events_deleted},
    }
    return res


async def get_budget_items_id(db: Session, id: int):

    query = db.query(models.BudgetItems)
    query = query.filter(and_(models.BudgetItems.id == id))

    budget_items_one = query.first()

    budget_items_one = (
        (
            budget_items_one.to_dict()
            if hasattr(budget_items_one, "to_dict")
            else vars(budget_items_one)
        )
        if budget_items_one
        else budget_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budget_items_one": budget_items_one},
    }
    return res


async def post_budget_items(db: Session, raw_data: schemas.PostBudgetItems):
    event_id: int = raw_data.event_id
    vendor_id: int = raw_data.vendor_id
    category: str = raw_data.category
    description: str = raw_data.description
    estimated_cost: float = raw_data.estimated_cost
    actual_cost: float = raw_data.actual_cost
    is_paid: int = raw_data.is_paid

    record_to_be_added = {
        "is_paid": is_paid,
        "category": category,
        "event_id": event_id,
        "vendor_id": vendor_id,
        "actual_cost": actual_cost,
        "description": description,
        "estimated_cost": estimated_cost,
    }
    new_budget_items = models.BudgetItems(**record_to_be_added)
    db.add(new_budget_items)
    db.commit()
    db.refresh(new_budget_items)
    budget_items_inserted_record = new_budget_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budget_items_inserted_record": budget_items_inserted_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    assigned_user_id: int = raw_data.assigned_user_id
    title: str = raw_data.title
    due_date: str = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    priority: str = raw_data.priority
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "due_date": due_date,
            "event_id": event_id,
            "priority": priority,
            "created_at": created_at,
            "assigned_user_id": assigned_user_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def put_budget_items_id(db: Session, raw_data: schemas.PutBudgetItemsId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    vendor_id: int = raw_data.vendor_id
    category: str = raw_data.category
    description: str = raw_data.description
    estimated_cost: float = raw_data.estimated_cost
    actual_cost: float = raw_data.actual_cost
    is_paid: int = raw_data.is_paid

    query = db.query(models.BudgetItems)
    query = query.filter(and_(models.BudgetItems.id == id))
    budget_items_edited_record = query.first()

    if budget_items_edited_record:
        for key, value in {
            "id": id,
            "is_paid": is_paid,
            "category": category,
            "event_id": event_id,
            "vendor_id": vendor_id,
            "actual_cost": actual_cost,
            "description": description,
            "estimated_cost": estimated_cost,
        }.items():
            setattr(budget_items_edited_record, key, value)

        db.commit()
        db.refresh(budget_items_edited_record)

        budget_items_edited_record = (
            budget_items_edited_record.to_dict()
            if hasattr(budget_items_edited_record, "to_dict")
            else vars(budget_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budget_items_edited_record": budget_items_edited_record},
    }
    return res


async def delete_budget_items_id(db: Session, id: int):

    query = db.query(models.BudgetItems)
    query = query.filter(and_(models.BudgetItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        budget_items_deleted = record_to_delete.to_dict()
    else:
        budget_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budget_items_deleted": budget_items_deleted},
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_all": events_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_budget_items(db: Session):

    query = db.query(models.BudgetItems)

    budget_items_all = query.all()
    budget_items_all = (
        [new_data.to_dict() for new_data in budget_items_all]
        if budget_items_all
        else budget_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"budget_items_all": budget_items_all},
    }
    return res


async def put_event_collaborators_event_id(
    db: Session, raw_data: schemas.PutEventCollaboratorsEventId
):
    event_id: int = raw_data.event_id
    user_id: int = raw_data.user_id
    role: str = raw_data.role
    invited_at: str = convert_to_datetime(raw_data.invited_at)

    query = db.query(models.EventCollaborators)
    query = query.filter(and_(models.EventCollaborators.event_id == event_id))
    event_collaborators_edited_record = query.first()

    if event_collaborators_edited_record:
        for key, value in {
            "role": role,
            "user_id": user_id,
            "event_id": event_id,
            "invited_at": invited_at,
        }.items():
            setattr(event_collaborators_edited_record, key, value)

        db.commit()
        db.refresh(event_collaborators_edited_record)

        event_collaborators_edited_record = (
            event_collaborators_edited_record.to_dict()
            if hasattr(event_collaborators_edited_record, "to_dict")
            else vars(event_collaborators_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "event_collaborators_edited_record": event_collaborators_edited_record
        },
    }
    return res


async def delete_event_collaborators_event_id(db: Session, event_id: int):

    query = db.query(models.EventCollaborators)
    query = query.filter(and_(models.EventCollaborators.event_id == event_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        event_collaborators_deleted = record_to_delete.to_dict()
    else:
        event_collaborators_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"event_collaborators_deleted": event_collaborators_deleted},
    }
    return res
