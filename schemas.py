from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminAccounts(BaseModel):
    id: str
    email: str
    password_hash: str
    created_at_dt: Optional[Any]=None


class ReadAdminAccounts(BaseModel):
    id: str
    email: str
    password_hash: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReferralClicks(BaseModel):
    id: str
    referral_slug: str
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: int
    clicked_at_dt: Optional[Any]=None


class ReadReferralClicks(BaseModel):
    id: str
    referral_slug: str
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: int
    clicked_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WaitlistEntries(BaseModel):
    id: str
    email: str
    referral_slug: str
    dashboard_token: str
    referral_count: int
    queue_position: int
    referred_by_id: Optional[str]=None
    is_approved: int
    created_at_dt: Optional[Any]=None


class ReadWaitlistEntries(BaseModel):
    id: str
    email: str
    referral_slug: str
    dashboard_token: str
    referral_count: int
    queue_position: int
    referred_by_id: Optional[str]=None
    is_approved: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostAdminAccounts(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password_hash: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminAccountsId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password_hash: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReferralClicks(BaseModel):
    id: str = Field(..., max_length=100)
    referral_slug: str = Field(..., max_length=50)
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: int = Field(...)
    clicked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralClicksId(BaseModel):
    id: str = Field(..., max_length=100)
    referral_slug: str = Field(..., max_length=50)
    ip_address: Optional[str]=None
    user_agent: Optional[str]=None
    converted: int = Field(...)
    clicked_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWaitlistEntries(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    referral_slug: str = Field(..., max_length=50)
    dashboard_token: str = Field(..., max_length=255)
    referral_count: int = Field(...)
    queue_position: int = Field(...)
    referred_by_id: Optional[str]=None
    is_approved: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWaitlistEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    referral_slug: str = Field(..., max_length=50)
    dashboard_token: str = Field(..., max_length=255)
    referral_count: int = Field(...)
    queue_position: int = Field(...)
    referred_by_id: Optional[str]=None
    is_approved: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWaitlistEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_waitlist_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReferralClicksIdQueryParams(BaseModel):
    """Query parameter validation for get_referral_clicks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralClicksIdQueryParams(BaseModel):
    """Query parameter validation for delete_referral_clicks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWaitlistEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_waitlist_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
