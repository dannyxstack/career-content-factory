from __future__ import annotations

import uuid
from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, ForeignKey, Index, JSON, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.mysql import LONGTEXT
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


def new_uuid() -> str:
    return str(uuid.uuid4())


class Base(DeclarativeBase):
    pass


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )


class Country(TimestampMixin, Base):
    __tablename__ = "countries"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    slug: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    country_code: Mapped[str | None] = mapped_column(String(8), unique=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    locale: Mapped[str] = mapped_column(String(16), nullable=False)
    currency: Mapped[str] = mapped_column(String(8), nullable=False)

    profiles: Mapped[list[OccupationCountryProfile]] = relationship(back_populates="country")


class Occupation(TimestampMixin, Base):
    __tablename__ = "occupations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    slug: Mapped[str] = mapped_column(String(160), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    also_known_as: Mapped[list[str] | None] = mapped_column(JSON)
    industry: Mapped[str | None] = mapped_column(String(255))
    skill_level: Mapped[str | None] = mapped_column(String(128))
    work_intensity: Mapped[str | None] = mapped_column(String(128))
    suitable_for: Mapped[list[str] | None] = mapped_column(JSON)

    profiles: Mapped[list[OccupationCountryProfile]] = relationship(back_populates="occupation")


class OccupationCountryProfile(TimestampMixin, Base):
    __tablename__ = "occupation_country_profiles"
    __table_args__ = (
        UniqueConstraint("occupation_id", "country_id", name="uq_profiles_occupation_country"),
        Index("idx_profiles_country_occupation", "country_id", "occupation_id"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    occupation_id: Mapped[str] = mapped_column(ForeignKey("occupations.id", ondelete="CASCADE"), nullable=False)
    country_id: Mapped[str] = mapped_column(ForeignKey("countries.id", ondelete="CASCADE"), nullable=False)
    locale: Mapped[str] = mapped_column(String(16), nullable=False)
    currency: Mapped[str] = mapped_column(String(8), nullable=False)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    research_payload: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False)
    typical_tasks: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    entry_pathways: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    licensing_notes: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    salary_notes: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    demand_signals: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    skills: Mapped[list[str]] = mapped_column(JSON, nullable=False)
    content_caveats: Mapped[list[str]] = mapped_column(JSON, nullable=False)

    occupation: Mapped[Occupation] = relationship(back_populates="profiles")
    country: Mapped[Country] = relationship(back_populates="profiles")
    generation_jobs: Mapped[list[GenerationJob]] = relationship(back_populates="profile")
    content_outputs: Mapped[list[ContentOutput]] = relationship(back_populates="profile")
    sources: Mapped[list[Source]] = relationship(back_populates="profile")


class GenerationJob(TimestampMixin, Base):
    __tablename__ = "generation_jobs"
    __table_args__ = (
        Index("idx_generation_jobs_profile_status", "occupation_country_profile_id", "status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    occupation_country_profile_id: Mapped[str] = mapped_column(
        ForeignKey("occupation_country_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    job_type: Mapped[str] = mapped_column(String(64), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    input_payload: Mapped[dict[str, Any]] = mapped_column(JSON, nullable=False)
    output_path: Mapped[str | None] = mapped_column(String(1024))
    error_message: Mapped[str | None] = mapped_column(Text)
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

    profile: Mapped[OccupationCountryProfile] = relationship(back_populates="generation_jobs")
    content_outputs: Mapped[list[ContentOutput]] = relationship(back_populates="generation_job")


class ContentOutput(TimestampMixin, Base):
    __tablename__ = "content_outputs"
    __table_args__ = (
        UniqueConstraint("generation_job_id", "output_type", name="uq_content_outputs_job_type"),
        Index("idx_content_outputs_profile_type", "occupation_country_profile_id", "output_type"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    generation_job_id: Mapped[str] = mapped_column(ForeignKey("generation_jobs.id", ondelete="CASCADE"), nullable=False)
    occupation_country_profile_id: Mapped[str] = mapped_column(
        ForeignKey("occupation_country_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    output_type: Mapped[str] = mapped_column(String(64), nullable=False)
    output_format: Mapped[str] = mapped_column(String(32), nullable=False)
    title: Mapped[str | None] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text)
    tags: Mapped[list[str] | None] = mapped_column(JSON)
    thumbnail_text: Mapped[str | None] = mapped_column(String(255))
    body: Mapped[str | None] = mapped_column(LONGTEXT)
    payload: Mapped[dict[str, Any] | None] = mapped_column(JSON)
    file_path: Mapped[str | None] = mapped_column(String(1024))

    generation_job: Mapped[GenerationJob] = relationship(back_populates="content_outputs")
    profile: Mapped[OccupationCountryProfile] = relationship(back_populates="content_outputs")


class Source(TimestampMixin, Base):
    __tablename__ = "sources"
    __table_args__ = (
        UniqueConstraint("occupation_country_profile_id", "source_name", name="uq_sources_profile_name"),
        Index("idx_sources_profile_priority", "occupation_country_profile_id", "priority"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    occupation_country_profile_id: Mapped[str] = mapped_column(
        ForeignKey("occupation_country_profiles.id", ondelete="CASCADE"),
        nullable=False,
    )
    source_name: Mapped[str] = mapped_column(String(255), nullable=False)
    source_type: Mapped[str] = mapped_column(String(64), nullable=False)
    url: Mapped[str | None] = mapped_column(String(1024))
    notes: Mapped[str | None] = mapped_column(Text)
    priority: Mapped[int] = mapped_column(default=100, nullable=False)

    profile: Mapped[OccupationCountryProfile] = relationship(back_populates="sources")
