from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class BanRecords(BaseModel):
    ip_hash: Optional[str]=None
    reason: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    is_permanent: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadBanRecords(BaseModel):
    ip_hash: Optional[str]=None
    reason: Optional[str]=None
    expires_at_dt: Optional[Any]=None
    is_permanent: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Interests(BaseModel):
    name: Optional[str]=None
    popularity_score: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadInterests(BaseModel):
    name: Optional[str]=None
    popularity_score: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ChatLogs(BaseModel):
    session_uuid: Optional[str]=None
    mode: Optional[str]=None
    messages_json: Optional[str]=None
    is_reported: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadChatLogs(BaseModel):
    session_uuid: Optional[str]=None
    mode: Optional[str]=None
    messages_json: Optional[str]=None
    is_reported: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reports(BaseModel):
    chat_log_id: Optional[int]=None
    reporter_ip_hash: Optional[str]=None
    reason_code: Optional[str]=None
    is_resolved: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadReports(BaseModel):
    chat_log_id: Optional[int]=None
    reporter_ip_hash: Optional[str]=None
    reason_code: Optional[str]=None
    is_resolved: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ChatInterestTags(BaseModel):
    chat_log_id: int
    interest_id: int
    created_at_dt: Optional[Any]=None


class ReadChatInterestTags(BaseModel):
    chat_log_id: int
    interest_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutInterestsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    popularity_score: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReports(BaseModel):
    chat_log_id: Optional[int]=None
    reporter_ip_hash: Optional[str]=None
    reason_code: Optional[str]=None
    is_resolved: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChatInterestTagsChatLogId(BaseModel):
    chat_log_id: int = Field(...)
    interest_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChatLogs(BaseModel):
    session_uuid: Optional[str]=None
    mode: Optional[str]=None
    messages_json: Optional[str]=None
    is_reported: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutChatLogsId(BaseModel):
    id: int = Field(...)
    session_uuid: Optional[str]=None
    mode: Optional[str]=None
    messages_json: Optional[str]=None
    is_reported: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBanRecords(BaseModel):
    ip_hash: Optional[str]=None
    reason: Optional[str]=None
    expires_at_dt: Optional[str]=None
    is_permanent: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBanRecordsId(BaseModel):
    id: int = Field(...)
    ip_hash: Optional[str]=None
    reason: Optional[str]=None
    expires_at_dt: Optional[str]=None
    is_permanent: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostChatInterestTags(BaseModel):
    chat_log_id: int = Field(...)
    interest_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInterests(BaseModel):
    name: Optional[str]=None
    popularity_score: Optional[int]=None
    is_moderated: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportsId(BaseModel):
    id: int = Field(...)
    chat_log_id: Optional[int]=None
    reporter_ip_hash: Optional[str]=None
    reason_code: Optional[str]=None
    is_resolved: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteInterestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChatInterestTagsChatLogIdQueryParams(BaseModel):
    """Query parameter validation for get_chat_interest_tags_chat_log_id"""
    chat_log_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetChatLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_chat_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChatLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_chat_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBanRecordsIdQueryParams(BaseModel):
    """Query parameter validation for get_ban_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBanRecordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ban_records_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteChatInterestTagsChatLogIdQueryParams(BaseModel):
    """Query parameter validation for delete_chat_interest_tags_chat_log_id"""
    chat_log_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetInterestsIdQueryParams(BaseModel):
    """Query parameter validation for get_interests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
