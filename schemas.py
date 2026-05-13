from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AdminConfig(BaseModel):
    position_boost_per_referral: int
    waitlist_title: Optional[str]=None
    live_counter_enabled: int
    updated_at_dt: Optional[Any]=None


class ReadAdminConfig(BaseModel):
    position_boost_per_referral: int
    waitlist_title: Optional[str]=None
    live_counter_enabled: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MagicLinks(BaseModel):
    user_id: int
    token: str
    expires_at_dt: Any
    is_used: int
    created_at_dt: Optional[Any]=None


class ReadMagicLinks(BaseModel):
    user_id: int
    token: str
    expires_at_dt: Any
    is_used: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ReferralEvents(BaseModel):
    referrer_user_id: int
    referred_user_id: int
    position_boost_applied: int
    converted_at_dt: Optional[Any]=None


class ReadReferralEvents(BaseModel):
    referrer_user_id: int
    referred_user_id: int
    position_boost_applied: int
    converted_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    referral_code: str
    referred_by_code: Optional[str]=None
    queue_position: int
    referral_count: int
    last_dashboard_access_dt: Optional[Any]=None
    signed_up_at_dt: Any


class ReadUserProfiles(BaseModel):
    user_id: int
    referral_code: str
    referred_by_code: Optional[str]=None
    queue_position: int
    referral_count: int
    last_dashboard_access_dt: Optional[Any]=None
    signed_up_at_dt: Any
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




class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAdminConfig(BaseModel):
    position_boost_per_referral: int = Field(...)
    waitlist_title: Optional[str]=None
    live_counter_enabled: int = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMagicLinks(BaseModel):
    user_id: int = Field(...)
    token: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    is_used: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMagicLinksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    token: str = Field(..., max_length=100)
    expires_at_dt: str = Field(..., max_length=100)
    is_used: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostReferralEvents(BaseModel):
    referrer_user_id: int = Field(...)
    referred_user_id: int = Field(...)
    position_boost_applied: int = Field(...)
    converted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReferralEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    referrer_user_id: int = Field(...)
    referred_user_id: int = Field(...)
    position_boost_applied: int = Field(...)
    converted_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminConfigId(BaseModel):
    id: str = Field(..., max_length=100)
    position_boost_per_referral: Union[int, float] = Field(...)
    waitlist_title: Optional[str]=None
    live_counter_enabled: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    referral_code: str = Field(..., max_length=20)
    referred_by_code: Optional[str]=None
    queue_position: Union[int, float] = Field(...)
    referral_count: Union[int, float] = Field(...)
    last_dashboard_access_dt: Optional[str]=None
    signed_up_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    referral_code: str = Field(..., max_length=20)
    referred_by_code: Optional[str]=None
    queue_position: Union[int, float] = Field(...)
    referral_count: Union[int, float] = Field(...)
    last_dashboard_access_dt: Optional[str]=None
    signed_up_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminConfigIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_config_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMagicLinksIdQueryParams(BaseModel):
    """Query parameter validation for get_magic_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMagicLinksIdQueryParams(BaseModel):
    """Query parameter validation for delete_magic_links_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReferralEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_referral_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReferralEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_referral_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminConfigIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_config_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
