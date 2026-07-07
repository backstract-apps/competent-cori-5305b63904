from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class LibraryBooks(BaseModel):
    title: str
    author: str
    isbn: Optional[str]=None
    genre: Optional[str]=None
    publisher: Optional[str]=None
    published_year: Optional[Union[int, float]]=None
    total_copies: Optional[Union[int, float]]=None
    available_copies: Optional[Union[int, float]]=None
    cover_image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLibraryBooks(BaseModel):
    title: str
    author: str
    isbn: Optional[str]=None
    genre: Optional[str]=None
    publisher: Optional[str]=None
    published_year: Optional[Union[int, float]]=None
    total_copies: Optional[Union[int, float]]=None
    available_copies: Optional[Union[int, float]]=None
    cover_image_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LibraryLoans(BaseModel):
    book_id: Optional[Union[int, float]]=None
    member_id: Optional[Union[int, float]]=None
    issued_date_dt: Optional[Any]=None
    due_date_dt: Optional[Any]=None
    returned_date_dt: Optional[Any]=None
    loan_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadLibraryLoans(BaseModel):
    book_id: Optional[Union[int, float]]=None
    member_id: Optional[Union[int, float]]=None
    issued_date_dt: Optional[Any]=None
    due_date_dt: Optional[Any]=None
    returned_date_dt: Optional[Any]=None
    loan_status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LibraryMembers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    email: Optional[str]=None
    phone: Optional[str]=None
    member_code: Optional[str]=None
    membership_status: Optional[str]=None
    joined_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadLibraryMembers(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: str
    email: Optional[str]=None
    phone: Optional[str]=None
    member_code: Optional[str]=None
    membership_status: Optional[str]=None
    joined_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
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




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostLibraryMembers(BaseModel):
    user_id: Optional[int]=None
    full_name: str = Field(..., max_length=255)
    email: Optional[str]=None
    phone: Optional[str]=None
    member_code: Optional[str]=None
    membership_status: Optional[str]=None
    joined_at_dt: Optional[str]=None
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



class PostLibraryLoans(BaseModel):
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    issued_date_dt: Optional[str]=None
    due_date_dt: Optional[str]=None
    returned_date_dt: Optional[str]=None
    loan_status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLibraryLoansId(BaseModel):
    id: str = Field(..., max_length=100)
    book_id: Optional[int]=None
    member_id: Optional[int]=None
    issued_date_dt: Optional[str]=None
    due_date_dt: Optional[str]=None
    returned_date_dt: Optional[str]=None
    loan_status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLibraryBooks(BaseModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    isbn: Optional[str]=None
    genre: Optional[str]=None
    publisher: Optional[str]=None
    published_year: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    cover_image_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLibraryBooksId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=255)
    isbn: Optional[str]=None
    genre: Optional[str]=None
    publisher: Optional[str]=None
    published_year: Optional[int]=None
    total_copies: Optional[int]=None
    available_copies: Optional[int]=None
    cover_image_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLibraryMembersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    full_name: str = Field(..., max_length=255)
    email: Optional[str]=None
    phone: Optional[str]=None
    member_code: Optional[str]=None
    membership_status: Optional[str]=None
    joined_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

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


class GetLibraryMembersIdQueryParams(BaseModel):
    """Query parameter validation for get_library_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLibraryLoansIdQueryParams(BaseModel):
    """Query parameter validation for get_library_loans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLibraryLoansIdQueryParams(BaseModel):
    """Query parameter validation for delete_library_loans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLibraryBooksIdQueryParams(BaseModel):
    """Query parameter validation for get_library_books_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLibraryBooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_library_books_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLibraryMembersIdQueryParams(BaseModel):
    """Query parameter validation for delete_library_members_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
