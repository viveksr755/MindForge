import {
    useMutation,
    useQuery,
    useQueryClient,
} from "@tanstack/react-query";

import {
    getSubjects,
    createSubject,
    updateSubject,
    archiveSubject,
    unarchiveSubject,
    deleteSubject,
} from "@/api/subjects";

import type {
    CreateSubjectRequest,
    UpdateSubjectRequest,
} from "@/types/subject";

const SUBJECTS_QUERY_KEY = ["subjects"];

export function useSubjects() {
    return useQuery({
        queryKey: SUBJECTS_QUERY_KEY,
        queryFn: getSubjects,
    });
}

export function useCreateSubject() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: (
            data: CreateSubjectRequest,
        ) => createSubject(data),

        onSuccess: () => {
            queryClient.invalidateQueries({
                queryKey: SUBJECTS_QUERY_KEY,
            });
        },
    });
}

export function useUpdateSubject() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: ({
            id,
            data,
        }: {
            id: string;
            data: UpdateSubjectRequest;
        }) => updateSubject(id, data),

        onSuccess: () => {
            queryClient.invalidateQueries({
                queryKey: SUBJECTS_QUERY_KEY,
            });
        },
    });
}

export function useArchiveSubject() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: archiveSubject,

        onSuccess: () => {
            queryClient.invalidateQueries({
                queryKey: SUBJECTS_QUERY_KEY,
            });
        },
    });
}

export function useUnarchiveSubject() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: unarchiveSubject,

        onSuccess: () => {
            queryClient.invalidateQueries({
                queryKey: SUBJECTS_QUERY_KEY,
            });
        },
    });
}

export function useDeleteSubject() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: deleteSubject,

        onSuccess: () => {
            queryClient.invalidateQueries({
                queryKey: SUBJECTS_QUERY_KEY,
            });
        },
    });
}