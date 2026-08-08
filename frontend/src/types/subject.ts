export interface Subject {
    id: string;
    user_id: string;
    name: string;
    description: string | null;
    color: string | null;
    icon: string | null;
    is_archived: boolean;
    created_at: string;
    updated_at: string;
}

export interface CreateSubjectRequest {
    name: string;
    description?: string | null;
    color?: string | null;
    icon?: string | null;
}

export interface UpdateSubjectRequest {
    name?: string;
    description?: string | null;
    color?: string | null;
    icon?: string | null;
    is_archived?: boolean;
}