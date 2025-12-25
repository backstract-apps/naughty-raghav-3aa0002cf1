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
        return datetime.now()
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


async def get_reports(db: Session):

    query = db.query(models.Reports)

    reports_all = query.all()
    reports_all = (
        [new_data.to_dict() for new_data in reports_all] if reports_all else reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_all": reports_all},
    }
    return res


async def put_interests_id(db: Session, raw_data: schemas.PutInterestsId):
    id: int = raw_data.id
    name: str = raw_data.name
    popularity_score: int = raw_data.popularity_score
    is_moderated: int = raw_data.is_moderated
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Interests)
    query = query.filter(and_(models.Interests.id == id))
    interests_edited_record = query.first()

    if interests_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_moderated": is_moderated,
            "created_at_dt": created_at_dt,
            "popularity_score": popularity_score,
        }.items():
            setattr(interests_edited_record, key, value)

        db.commit()

        # db.refresh(interests_edited_record)

        interests_edited_record = (
            interests_edited_record.to_dict()
            if hasattr(interests_edited_record, "to_dict")
            else vars(interests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_edited_record": interests_edited_record},
    }
    return res


async def delete_interests_id(db: Session, id: int):

    query = db.query(models.Interests)
    query = query.filter(and_(models.Interests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        interests_deleted = record_to_delete.to_dict()
    else:
        interests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_deleted": interests_deleted},
    }
    return res


async def get_chat_interest_tags_chat_log_id(db: Session, chat_log_id: int):

    query = db.query(models.ChatInterestTags)
    query = query.filter(and_(models.ChatInterestTags.chat_log_id == chat_log_id))

    chat_interest_tags_one = query.first()

    chat_interest_tags_one = (
        (
            chat_interest_tags_one.to_dict()
            if hasattr(chat_interest_tags_one, "to_dict")
            else vars(chat_interest_tags_one)
        )
        if chat_interest_tags_one
        else chat_interest_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_interest_tags_one": chat_interest_tags_one},
    }
    return res


async def post_reports(db: Session, raw_data: schemas.PostReports):
    chat_log_id: int = raw_data.chat_log_id
    reporter_ip_hash: str = raw_data.reporter_ip_hash
    reason_code: str = raw_data.reason_code
    is_resolved: int = raw_data.is_resolved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "chat_log_id": chat_log_id,
        "is_resolved": is_resolved,
        "reason_code": reason_code,
        "created_at_dt": created_at_dt,
        "reporter_ip_hash": reporter_ip_hash,
    }
    new_reports = models.Reports(**record_to_be_added)
    db.add(new_reports)
    db.commit()
    # db.refresh(new_reports)
    reports_inserted_record = new_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_inserted_record": reports_inserted_record},
    }
    return res


async def put_chat_interest_tags_chat_log_id(
    db: Session, raw_data: schemas.PutChatInterestTagsChatLogId
):
    chat_log_id: int = raw_data.chat_log_id
    interest_id: int = raw_data.interest_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ChatInterestTags)
    query = query.filter(and_(models.ChatInterestTags.chat_log_id == chat_log_id))
    chat_interest_tags_edited_record = query.first()

    if chat_interest_tags_edited_record:
        for key, value in {
            "chat_log_id": chat_log_id,
            "interest_id": interest_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(chat_interest_tags_edited_record, key, value)

        db.commit()

        # db.refresh(chat_interest_tags_edited_record)

        chat_interest_tags_edited_record = (
            chat_interest_tags_edited_record.to_dict()
            if hasattr(chat_interest_tags_edited_record, "to_dict")
            else vars(chat_interest_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_interest_tags_edited_record": chat_interest_tags_edited_record},
    }
    return res


async def delete_reports_id(db: Session, id: int):

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reports_deleted = record_to_delete.to_dict()
    else:
        reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_deleted": reports_deleted},
    }
    return res


async def get_chat_logs_id(db: Session, id: int):

    query = db.query(models.ChatLogs)
    query = query.filter(and_(models.ChatLogs.id == id))

    chat_logs_one = query.first()

    chat_logs_one = (
        (
            chat_logs_one.to_dict()
            if hasattr(chat_logs_one, "to_dict")
            else vars(chat_logs_one)
        )
        if chat_logs_one
        else chat_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_logs_one": chat_logs_one},
    }
    return res


async def post_chat_logs(db: Session, raw_data: schemas.PostChatLogs):
    session_uuid: str = raw_data.session_uuid
    mode: str = raw_data.mode
    messages_json: str = raw_data.messages_json
    is_reported: int = raw_data.is_reported
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "mode": mode,
        "is_reported": is_reported,
        "session_uuid": session_uuid,
        "created_at_dt": created_at_dt,
        "messages_json": messages_json,
    }
    new_chat_logs = models.ChatLogs(**record_to_be_added)
    db.add(new_chat_logs)
    db.commit()
    # db.refresh(new_chat_logs)
    chat_logs_inserted_record = new_chat_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_logs_inserted_record": chat_logs_inserted_record},
    }
    return res


async def put_chat_logs_id(db: Session, raw_data: schemas.PutChatLogsId):
    id: int = raw_data.id
    session_uuid: str = raw_data.session_uuid
    mode: str = raw_data.mode
    messages_json: str = raw_data.messages_json
    is_reported: int = raw_data.is_reported
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ChatLogs)
    query = query.filter(and_(models.ChatLogs.id == id))
    chat_logs_edited_record = query.first()

    if chat_logs_edited_record:
        for key, value in {
            "id": id,
            "mode": mode,
            "is_reported": is_reported,
            "session_uuid": session_uuid,
            "created_at_dt": created_at_dt,
            "messages_json": messages_json,
        }.items():
            setattr(chat_logs_edited_record, key, value)

        db.commit()

        # db.refresh(chat_logs_edited_record)

        chat_logs_edited_record = (
            chat_logs_edited_record.to_dict()
            if hasattr(chat_logs_edited_record, "to_dict")
            else vars(chat_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_logs_edited_record": chat_logs_edited_record},
    }
    return res


async def delete_chat_logs_id(db: Session, id: int):

    query = db.query(models.ChatLogs)
    query = query.filter(and_(models.ChatLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        chat_logs_deleted = record_to_delete.to_dict()
    else:
        chat_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_logs_deleted": chat_logs_deleted},
    }
    return res


async def get_ban_records_id(db: Session, id: int):

    query = db.query(models.BanRecords)
    query = query.filter(and_(models.BanRecords.id == id))

    ban_records_one = query.first()

    ban_records_one = (
        (
            ban_records_one.to_dict()
            if hasattr(ban_records_one, "to_dict")
            else vars(ban_records_one)
        )
        if ban_records_one
        else ban_records_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ban_records_one": ban_records_one},
    }
    return res


async def post_ban_records(db: Session, raw_data: schemas.PostBanRecords):
    ip_hash: str = raw_data.ip_hash
    reason: str = raw_data.reason
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    is_permanent: int = raw_data.is_permanent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "reason": reason,
        "ip_hash": ip_hash,
        "is_permanent": is_permanent,
        "created_at_dt": created_at_dt,
        "expires_at_dt": expires_at_dt,
    }
    new_ban_records = models.BanRecords(**record_to_be_added)
    db.add(new_ban_records)
    db.commit()
    # db.refresh(new_ban_records)
    ban_records_inserted_record = new_ban_records.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ban_records_inserted_record": ban_records_inserted_record},
    }
    return res


async def put_ban_records_id(db: Session, raw_data: schemas.PutBanRecordsId):
    id: int = raw_data.id
    ip_hash: str = raw_data.ip_hash
    reason: str = raw_data.reason
    expires_at_dt: str = convert_to_datetime(raw_data.expires_at_dt)
    is_permanent: int = raw_data.is_permanent
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.BanRecords)
    query = query.filter(and_(models.BanRecords.id == id))
    ban_records_edited_record = query.first()

    if ban_records_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "ip_hash": ip_hash,
            "is_permanent": is_permanent,
            "created_at_dt": created_at_dt,
            "expires_at_dt": expires_at_dt,
        }.items():
            setattr(ban_records_edited_record, key, value)

        db.commit()

        # db.refresh(ban_records_edited_record)

        ban_records_edited_record = (
            ban_records_edited_record.to_dict()
            if hasattr(ban_records_edited_record, "to_dict")
            else vars(ban_records_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ban_records_edited_record": ban_records_edited_record},
    }
    return res


async def delete_ban_records_id(db: Session, id: int):

    query = db.query(models.BanRecords)
    query = query.filter(and_(models.BanRecords.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        ban_records_deleted = record_to_delete.to_dict()
    else:
        ban_records_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ban_records_deleted": ban_records_deleted},
    }
    return res


async def get_chat_interest_tags(db: Session):

    query = db.query(models.ChatInterestTags)

    chat_interest_tags_all = query.all()
    chat_interest_tags_all = (
        [new_data.to_dict() for new_data in chat_interest_tags_all]
        if chat_interest_tags_all
        else chat_interest_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_interest_tags_all": chat_interest_tags_all},
    }
    return res


async def post_chat_interest_tags(db: Session, raw_data: schemas.PostChatInterestTags):
    chat_log_id: int = raw_data.chat_log_id
    interest_id: int = raw_data.interest_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "chat_log_id": chat_log_id,
        "interest_id": interest_id,
        "created_at_dt": created_at_dt,
    }
    new_chat_interest_tags = models.ChatInterestTags(**record_to_be_added)
    db.add(new_chat_interest_tags)
    db.commit()
    # db.refresh(new_chat_interest_tags)
    chat_interest_tags_inserted_record = new_chat_interest_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "chat_interest_tags_inserted_record": chat_interest_tags_inserted_record
        },
    }
    return res


async def get_chat_logs(db: Session):

    query = db.query(models.ChatLogs)

    chat_logs_all = query.all()
    chat_logs_all = (
        [new_data.to_dict() for new_data in chat_logs_all]
        if chat_logs_all
        else chat_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_logs_all": chat_logs_all},
    }
    return res


async def get_reports_id(db: Session, id: int):

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))

    reports_one = query.first()

    reports_one = (
        (
            reports_one.to_dict()
            if hasattr(reports_one, "to_dict")
            else vars(reports_one)
        )
        if reports_one
        else reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_one": reports_one},
    }
    return res


async def delete_chat_interest_tags_chat_log_id(db: Session, chat_log_id: int):

    query = db.query(models.ChatInterestTags)
    query = query.filter(and_(models.ChatInterestTags.chat_log_id == chat_log_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        chat_interest_tags_deleted = record_to_delete.to_dict()
    else:
        chat_interest_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"chat_interest_tags_deleted": chat_interest_tags_deleted},
    }
    return res


async def get_interests(db: Session):

    query = db.query(models.Interests)

    interests_all = query.all()
    interests_all = (
        [new_data.to_dict() for new_data in interests_all]
        if interests_all
        else interests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_all": interests_all},
    }
    return res


async def get_interests_id(db: Session, id: int):

    query = db.query(models.Interests)
    query = query.filter(and_(models.Interests.id == id))

    interests_one = query.first()

    interests_one = (
        (
            interests_one.to_dict()
            if hasattr(interests_one, "to_dict")
            else vars(interests_one)
        )
        if interests_one
        else interests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_one": interests_one},
    }
    return res


async def post_interests(db: Session, raw_data: schemas.PostInterests):
    name: str = raw_data.name
    popularity_score: int = raw_data.popularity_score
    is_moderated: int = raw_data.is_moderated
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "is_moderated": is_moderated,
        "created_at_dt": created_at_dt,
        "popularity_score": popularity_score,
    }
    new_interests = models.Interests(**record_to_be_added)
    db.add(new_interests)
    db.commit()
    # db.refresh(new_interests)
    interests_inserted_record = new_interests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"interests_inserted_record": interests_inserted_record},
    }
    return res


async def put_reports_id(db: Session, raw_data: schemas.PutReportsId):
    id: int = raw_data.id
    chat_log_id: int = raw_data.chat_log_id
    reporter_ip_hash: str = raw_data.reporter_ip_hash
    reason_code: str = raw_data.reason_code
    is_resolved: int = raw_data.is_resolved
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))
    reports_edited_record = query.first()

    if reports_edited_record:
        for key, value in {
            "id": id,
            "chat_log_id": chat_log_id,
            "is_resolved": is_resolved,
            "reason_code": reason_code,
            "created_at_dt": created_at_dt,
            "reporter_ip_hash": reporter_ip_hash,
        }.items():
            setattr(reports_edited_record, key, value)

        db.commit()

        # db.refresh(reports_edited_record)

        reports_edited_record = (
            reports_edited_record.to_dict()
            if hasattr(reports_edited_record, "to_dict")
            else vars(reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_edited_record": reports_edited_record},
    }
    return res


async def get_ban_records(db: Session):

    query = db.query(models.BanRecords)

    ban_records_all = query.all()
    ban_records_all = (
        [new_data.to_dict() for new_data in ban_records_all]
        if ban_records_all
        else ban_records_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"ban_records_all": ban_records_all},
    }
    return res
