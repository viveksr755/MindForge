from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy.orm import Session

from app.domains.study.exceptions import (
    NoRunningStudySessionError,
    StudySessionAlreadyPausedError,
    StudySessionAlreadyRunningError,
    StudySessionNotFoundError,
    StudySessionNotPausedError,
)
from app.domains.study.model import (
    StudySession,
    StudySessionStatus,
)
from app.domains.study.repository import StudyRepository
from app.domains.study.schema import (
    StartStudySessionRequest,
    StopStudySessionRequest,
    UpdateStudySessionRequest,
)


class StudyService:
    """
    Business logic for Study Sessions.

    Responsibilities
    ----------------
    • Start Session
    • Pause Session
    • Resume Session
    • Stop Session
    • Update Session
    • Delete Session

    The Service owns all transactions.
    """

    def __init__(
        self,
        repository: StudyRepository,
        db: Session,
    ) -> None:

        self.repository = repository
        self.db = db

    # ==========================================================
    # Helpers
    # ==========================================================

    @staticmethod
    def _now() -> datetime:
        """
        Returns the current UTC time.
        """
        return datetime.now(UTC)

    @staticmethod
    def _calculate_study_duration(
        session: StudySession,
        end_time: datetime,
    ) -> int:
        """
        Calculates the effective study duration.

        Study Duration =
            Total Elapsed Time
            - Total Pause Time
        """

        total_seconds = int(
            (
                end_time - session.started_at
            ).total_seconds()
        )

        duration = (
            total_seconds
            - session.pause_duration_seconds
        )

        return max(duration, 0)

    # ==========================================================
    # Start Session
    # ==========================================================

    def start_session(
        self,
        *,
        user_id: UUID,
        request: StartStudySessionRequest,
    ) -> StudySession:

        if self.repository.has_active_session(
            user_id
        ):
            raise StudySessionAlreadyRunningError()

        session = StudySession(
            user_id=user_id,
            subject_id=request.subject_id,
            topic=request.topic,
            notes=request.notes,
            status=StudySessionStatus.RUNNING,
            started_at=self._now(),
            study_duration_seconds=0,
            pause_duration_seconds=0,
        )

        session = self.repository.create(session)

        self.db.commit()
        self.db.refresh(session)

        return session

        # ==========================================================
    # Pause Session
    # ==========================================================

    def pause_session(
        self,
        *,
        user_id: UUID,
    ) -> StudySession:

        session = self.repository.get_running_session(
            user_id
        )

        if session is None:
            raise NoRunningStudySessionError()

        session.status = StudySessionStatus.PAUSED
        session.paused_at = self._now()

        self.repository.save()

        self.db.commit()
        self.db.refresh(session)

        return session

    # ==========================================================
    # Resume Session
    # ==========================================================

    def resume_session(
        self,
        *,
        user_id: UUID,
    ) -> StudySession:

        session = self.repository.get_paused_session(
            user_id
        )

        if session is None:
            raise StudySessionNotPausedError()

        now = self._now()

        if session.paused_at is not None:
            session.pause_duration_seconds += int(
                (
                    now - session.paused_at
                ).total_seconds()
            )

        session.paused_at = None
        session.status = StudySessionStatus.RUNNING

        self.repository.save()

        self.db.commit()
        self.db.refresh(session)

        return session

    # ==========================================================
    # Stop Session
    # ==========================================================

    def stop_session(
        self,
        *,
        user_id: UUID,
        request: StopStudySessionRequest,
    ) -> StudySession:

        session = self.repository.get_active_session(
            user_id
        )

        if session is None:
            raise NoRunningStudySessionError()

        now = self._now()

        # ---------------------------------------------
        # If the session is currently paused,
        # account for the final paused interval.
        # ---------------------------------------------

        if (
            session.status == StudySessionStatus.PAUSED
            and session.paused_at is not None
        ):
            session.pause_duration_seconds += int(
                (
                    now - session.paused_at
                ).total_seconds()
            )

            session.paused_at = None

        session.ended_at = now
        session.status = StudySessionStatus.COMPLETED

        session.study_duration_seconds = (
            self._calculate_study_duration(
                session,
                now,
            )
        )

        if request.notes is not None:
            session.notes = request.notes

        self.repository.save()

        self.db.commit()
        self.db.refresh(session)

        return session

        # ==========================================================
    # Get Session
    # ==========================================================

    def get_session(
        self,
        *,
        user_id: UUID,
        session_id: UUID,
    ) -> StudySession:

        session = self.repository.get_by_id(
            session_id
        )

        if session is None:
            raise StudySessionNotFoundError()

        if session.user_id != user_id:
            raise StudySessionNotFoundError()

        return session

    # ==========================================================
    # List Sessions
    # ==========================================================

    def list_sessions(
        self,
        user_id: UUID,
    ) -> list[StudySession]:

        return self.repository.list_sessions(
            user_id
        )

    # ==========================================================
    # Update Session
    # ==========================================================

    def update_session(
        self,
        *,
        user_id: UUID,
        session_id: UUID,
        request: UpdateStudySessionRequest,
    ) -> StudySession:

        session = self.repository.get_by_id(
            session_id
        )

        if session is None:
            raise StudySessionNotFoundError()

        if session.user_id != user_id:
            raise StudySessionNotFoundError()

        if request.subject_id is not None:
            session.subject_id = request.subject_id

        if request.topic is not None:
            session.topic = request.topic

        if request.notes is not None:
            session.notes = request.notes

        self.repository.save()

        self.db.commit()
        self.db.refresh(session)

        return session

    # ==========================================================
    # Delete Session
    # ==========================================================

    def delete_session(
        self,
        *,
        user_id: UUID,
        session_id: UUID,
    ) -> None:

        session = self.repository.get_by_id(
            session_id
        )

        if session is None:
            raise StudySessionNotFoundError()

        if session.user_id != user_id:
            raise StudySessionNotFoundError()

        self.repository.delete(
            session
        )

        self.db.commit()