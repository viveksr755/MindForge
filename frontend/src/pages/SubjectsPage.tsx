import { useState } from "react";
import { Plus, Search } from "lucide-react";
import { ApiError } from "@/api/client";
import {
    DeleteSubjectDialog,
    EmptySubjects,
    SubjectDialog,
    SubjectTable,
} from "@/components/subjects";

import {
    useArchiveSubject,
    useCreateSubject,
    useDeleteSubject,
    useSubjects,
    useUnarchiveSubject,
    useUpdateSubject,
} from "@/hooks/useSubjects";

import type {
    CreateSubjectRequest,
    Subject,
    UpdateSubjectRequest,
} from "@/types/subject";

export default function SubjectsPage() {
    const [dialogOpen, setDialogOpen] = useState(false);

    const [editingSubject, setEditingSubject] =
        useState<Subject | null>(null);

    const [deletingSubject, setDeletingSubject] =
        useState<Subject | null>(null);

    const [search, setSearch] = useState("");

    const subjectsQuery = useSubjects();

    const createMutation = useCreateSubject();
    const updateMutation = useUpdateSubject();
    const archiveMutation = useArchiveSubject();
    const unarchiveMutation = useUnarchiveSubject();
    const deleteMutation = useDeleteSubject();

    const subjects = subjectsQuery.data ?? [];

    const filteredSubjects = subjects.filter(
        (subject) => {
            const query = search
                .trim()
                .toLowerCase();

            if (!query) {
                return true;
            }

            return (
                subject.name
                    .toLowerCase()
                    .includes(query) ||
                subject.description
                    ?.toLowerCase()
                    .includes(query)
            );
        },
    );

    function handleAdd() {
        setEditingSubject(null);
        setDialogOpen(true);
    }

    function handleEdit(subject: Subject) {
        setEditingSubject(subject);
        setDialogOpen(true);
    }

    function handleCloseDialog() {
        if (
            createMutation.isPending ||
            updateMutation.isPending
        ) {
            return;
        }

        setDialogOpen(false);
        setEditingSubject(null);
    }

    function handleSubmit(
        data:
            | CreateSubjectRequest
            | UpdateSubjectRequest,
    ) {
        if (editingSubject) {
            updateMutation.mutate(
                {
                    id: editingSubject.id,
                    data: data as UpdateSubjectRequest,
                },
                {
                    onSuccess: () => {
                        handleCloseDialog();
                    },
                },
            );

            return;
        }

        createMutation.mutate(
            data as CreateSubjectRequest,
            {
                onSuccess: () => {
                    handleCloseDialog();
                },
            },
        );
    }

    function handleDelete() {
    if (!deletingSubject) {
        return;
    }

    deleteMutation.mutate(
        deletingSubject.id,
        {
            onSuccess: () => {
                setDeletingSubject(null);
            },
        },
    );
}

    const dialogLoading =
        createMutation.isPending ||
        updateMutation.isPending;

    const deleteError =
    deleteMutation.error instanceof ApiError
        ? deleteMutation.error.detail
        : deleteMutation.error instanceof Error
            ? deleteMutation.error.message
            : null;

    return (
        <div className="space-y-8">

            {/* Header */}

            <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">

                <div>

                    <h1 className="text-3xl font-bold">
                        Subjects
                    </h1>

                    <p className="mt-1 text-muted-foreground">
                        Organize the subjects you are currently studying.
                    </p>

                </div>

                <button
                    type="button"
                    onClick={handleAdd}
                    className="inline-flex items-center justify-center gap-2 rounded-md bg-primary px-4 py-2 text-sm font-medium text-primary-foreground hover:opacity-90"
                >
                    <Plus className="h-4 w-4" />
                    Add Subject
                </button>

            </div>

            {/* Search */}

            {subjects.length > 0 && (
                <div className="relative max-w-md">

                    <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground" />

                    <input
                        value={search}
                        onChange={(event) =>
                            setSearch(event.target.value)
                        }
                        placeholder="Search subjects..."
                        className="w-full rounded-md border bg-background py-2 pl-10 pr-4 text-sm outline-none focus:ring-2 focus:ring-primary"
                    />

                </div>
            )}

            {/* Loading */}

            {subjectsQuery.isLoading && (

                <div className="flex min-h-48 items-center justify-center">

                    <div className="text-sm text-muted-foreground">
                        Loading subjects...
                    </div>

                </div>

            )}

            {/* Error */}

            {subjectsQuery.isError && (

                <div className="rounded-xl border border-destructive/30 bg-destructive/10 p-6">

                    <h2 className="font-semibold text-destructive">
                        Failed to load subjects
                    </h2>

                    <p className="mt-2 text-sm text-destructive/80">
                        {subjectsQuery.error instanceof Error
                            ? subjectsQuery.error.message
                            : "Something went wrong."}
                    </p>

                    <button
                        type="button"
                        onClick={() =>
                            subjectsQuery.refetch()
                        }
                        className="mt-4 rounded-md border px-4 py-2 text-sm font-medium hover:bg-background"
                    >
                        Try Again
                    </button>

                </div>

            )}

            {/* Empty */}

            {!subjectsQuery.isLoading &&
                !subjectsQuery.isError &&
                subjects.length === 0 && (

                    <EmptySubjects
                        onAdd={handleAdd}
                    />

                )}

            {/* No search results */}

            {!subjectsQuery.isLoading &&
                !subjectsQuery.isError &&
                subjects.length > 0 &&
                filteredSubjects.length === 0 && (

                    <div className="rounded-xl border border-dashed p-10 text-center">

                        <h2 className="font-semibold">
                            No matching subjects
                        </h2>

                        <p className="mt-2 text-sm text-muted-foreground">
                            Try a different search term.
                        </p>

                    </div>

                )}

            {/* Table */}

            {!subjectsQuery.isLoading &&
                !subjectsQuery.isError &&
                filteredSubjects.length > 0 && (

                    <SubjectTable
                        subjects={filteredSubjects}
                        onEdit={handleEdit}
                        onDelete={setDeletingSubject}
                        onArchive={(subject) =>
                            archiveMutation.mutate(
                                subject.id,
                            )
                        }
                        onUnarchive={(subject) =>
                            unarchiveMutation.mutate(
                                subject.id,
                            )
                        }
                    />

                )}

            {/* Create/Edit Dialog */}

            <SubjectDialog
                open={dialogOpen}
                subject={editingSubject}
                loading={dialogLoading}
                onClose={handleCloseDialog}
                onSubmit={handleSubmit}
            />

            {/* Delete Dialog */}

            <DeleteSubjectDialog
    open={Boolean(deletingSubject)}
    subject={deletingSubject}
    loading={deleteMutation.isPending}
    error={deleteError}
    onClose={() => {
        if (!deleteMutation.isPending) {
            setDeletingSubject(null);
        }
    }}
    onConfirm={handleDelete}
/>

        </div>
    );
}