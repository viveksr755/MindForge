import {
    get,
    post,
    patch,
    del,
} from "@/api/client";

import type {
    Subject,
    CreateSubjectRequest,
    UpdateSubjectRequest,
} from "@/types/subject";

export function getSubjects() {
    return get<Subject[]>("/subjects/");
}

export function getSubject(id: string) {
    return get<Subject>(`/subjects/${id}`);
}

export function createSubject(
    data: CreateSubjectRequest,
) {
    return post<Subject>(
        "/subjects/",
        data,
    );
}

export function updateSubject(
    id: string,
    data: UpdateSubjectRequest,
) {
    return patch<Subject>(
        `/subjects/${id}`,
        data,
    );
}

export function archiveSubject(id: string) {
    return post<Subject>(
        `/subjects/${id}/archive`,
        {},
    );
}

export function unarchiveSubject(id: string) {
    return post<Subject>(
        `/subjects/${id}/unarchive`,
        {},
    );
}

export function deleteSubject(id: string) {
    return del<void>(
        `/subjects/${id}`,
    );
}