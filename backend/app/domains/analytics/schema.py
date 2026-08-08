from __future__ import annotations

from datetime import date

from pydantic import BaseModel


# ==========================================================
# Overview
# ==========================================================

class AnalyticsOverviewResponse(BaseModel):

    total_minutes: int

    total_sessions: int

    completed_sessions: int

    average_session_minutes: float

    longest_session_minutes: int

    shortest_session_minutes: int


# ==========================================================
# Daily Analytics
# ==========================================================

class DailyAnalyticsItem(BaseModel):

    date: date

    minutes: int


class DailyAnalyticsResponse(BaseModel):

    items: list[DailyAnalyticsItem]


# ==========================================================
# Weekly Analytics
# ==========================================================

class WeeklyAnalyticsItem(BaseModel):

    week: str

    minutes: int


class WeeklyAnalyticsResponse(BaseModel):

    items: list[WeeklyAnalyticsItem]


# ==========================================================
# Monthly Analytics
# ==========================================================

class MonthlyAnalyticsItem(BaseModel):

    month: str

    minutes: int


class MonthlyAnalyticsResponse(BaseModel):

    items: list[MonthlyAnalyticsItem]


# ==========================================================
# Subject Analytics
# ==========================================================

class SubjectAnalyticsItem(BaseModel):

    subject_name: str

    total_minutes: int


class SubjectAnalyticsResponse(BaseModel):

    items: list[SubjectAnalyticsItem]