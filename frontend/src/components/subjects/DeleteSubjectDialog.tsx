import { useEffect, useRef } from "react";

import type { Subject } from "@/types/subject";

interface DeleteSubjectDialogProps {
    open: boolean;
    subject: Subject | null;
    loading?: boolean;
    error?: string | null;
    onClose: () => void;
    onConfirm: () => void;
}

export default function DeleteSubjectDialog({
    open,
    subject,
    loading = false,
    error = null,
    onClose,
    onConfirm,
}: DeleteSubjectDialogProps) {
    const dialogRef = useRef<HTMLDialogElement>(null);

    useEffect(() => {
        const dialog = dialogRef.current;

        if (!dialog) {
            return;
        }

        if (open && !dialog.open) {
            dialog.showModal();
        }

        if (!open && dialog.open) {
            dialog.close();
        }
    }, [open]);

    return (
        <dialog
            ref={dialogRef}
            onCancel={(event) => {
                event.preventDefault();

                if (!loading) {
                    onClose();
                }
            }}
            onClose={() => {
                if (!loading) {
                    onClose();
                }
            }}
            className="w-full max-w-md rounded-xl border border-border bg-background p-0 text-foreground shadow-xl backdrop:bg-black/50"
        >
            <div className="p-6">

                {/* Header */}
                <div>
                    <h2 className="text-xl font-semibold">
                        Delete Subject
                    </h2>

                    <p className="mt-3 text-sm text-muted-foreground">
                        Are you sure you want to delete{" "}
                        <strong className="text-foreground">
                            {subject?.name}
                        </strong>
                        ?
                    </p>

                    <p className="mt-2 text-sm text-muted-foreground">
                        A subject with existing study sessions
                        cannot be deleted.
                    </p>
                </div>

                {/* Error */}
                {error && (
                    <div className="mt-4 rounded-md border border-destructive/30 bg-destructive/10 p-3 text-sm text-destructive">
                        {error}
                    </div>
                )}

                {/* Actions */}
                <div className="mt-8 flex justify-end gap-3">

                    <button
                        type="button"
                        onClick={onClose}
                        disabled={loading}
                        className="rounded-md border border-border bg-background px-4 py-2 text-sm font-medium hover:bg-muted disabled:cursor-not-allowed disabled:opacity-50"
                    >
                        Cancel
                    </button>

                    <button
                        type="button"
                        onClick={onConfirm}
                        disabled={loading || !subject}
                        className="rounded-md bg-red-600 px-4 py-2 text-sm font-medium text-white hover:bg-red-700 disabled:cursor-not-allowed disabled:opacity-50"
                    >
                        {loading ? "Deleting..." : "Delete"}
                    </button>

                </div>

            </div>
        </dialog>
    );
}