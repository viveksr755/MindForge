import {
    useEffect,
    useRef,
    useState,
} from "react";

import type {
    CreateSubjectRequest,
    Subject,
    UpdateSubjectRequest,
} from "@/types/subject";

interface SubjectDialogProps {
    open: boolean;
    subject?: Subject | null;
    loading?: boolean;
    onClose: () => void;
    onSubmit: (
        data: CreateSubjectRequest | UpdateSubjectRequest,
    ) => void;
}

export default function SubjectDialog({
    open,
    subject,
    loading = false,
    onClose,
    onSubmit,
}: SubjectDialogProps) {
    const dialogRef = useRef<HTMLDialogElement>(null);

    const [name, setName] = useState("");
    const [description, setDescription] = useState("");
    const [color, setColor] = useState("#6366f1");
    const [icon, setIcon] = useState("");

    const editing = Boolean(subject);

    useEffect(() => {
        if (subject) {
            setName(subject.name);
            setDescription(subject.description ?? "");
            setColor(subject.color ?? "#6366f1");
            setIcon(subject.icon ?? "");
        } else {
            setName("");
            setDescription("");
            setColor("#6366f1");
            setIcon("");
        }
    }, [subject, open]);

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

    function handleSubmit(
        event: React.FormEvent<HTMLFormElement>,
    ) {
        event.preventDefault();

        const data = {
            name: name.trim(),
            description: description.trim() || null,
            color: color || null,
            icon: icon.trim() || null,
        };

        onSubmit(data);
    }

    return (
        <dialog
            ref={dialogRef}
            onClose={onClose}
            className="w-full max-w-lg rounded-xl border bg-background p-0 text-foreground shadow-xl backdrop:bg-black/50"
        >

            <form
                onSubmit={handleSubmit}
                className="p-6"
            >

                <div className="mb-6">

                    <h2 className="text-xl font-semibold">
                        {editing
                            ? "Edit Subject"
                            : "Create Subject"}
                    </h2>

                    <p className="mt-1 text-sm text-muted-foreground">
                        {editing
                            ? "Update your subject details."
                            : "Add a new subject to MindForge."}
                    </p>

                </div>

                <div className="space-y-5">

                    <div>
                        <label className="mb-2 block text-sm font-medium">
                            Name
                        </label>

                        <input
                            value={name}
                            onChange={(event) =>
                                setName(event.target.value)
                            }
                            required
                            maxLength={100}
                            placeholder="e.g. Python"
                            className="w-full rounded-md border bg-background px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-primary"
                        />
                    </div>

                    <div>
                        <label className="mb-2 block text-sm font-medium">
                            Description
                        </label>

                        <textarea
                            value={description}
                            onChange={(event) =>
                                setDescription(event.target.value)
                            }
                            rows={3}
                            placeholder="What are you studying?"
                            className="w-full resize-none rounded-md border bg-background px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-primary"
                        />
                    </div>

                    <div className="grid grid-cols-[1fr_auto] gap-4">

                        <div>

                            <label className="mb-2 block text-sm font-medium">
                                Color
                            </label>

                            <input
                                type="text"
                                value={color}
                                onChange={(event) =>
                                    setColor(event.target.value)
                                }
                                placeholder="#6366f1"
                                className="w-full rounded-md border bg-background px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-primary"
                            />

                        </div>

                        <div>

                            <label className="mb-2 block text-sm font-medium">
                                Preview
                            </label>

                            <div
                                className="h-10 w-10 rounded-md border"
                                style={{
                                    backgroundColor: color || "#6366f1",
                                }}
                            />

                        </div>

                    </div>

                    <div>
                        <label className="mb-2 block text-sm font-medium">
                            Icon
                        </label>

                        <input
                            value={icon}
                            onChange={(event) =>
                                setIcon(event.target.value)
                            }
                            placeholder="e.g. 🐍"
                            maxLength={50}
                            className="w-full rounded-md border bg-background px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-primary"
                        />
                    </div>

                </div>

                <div className="mt-8 flex justify-end gap-3">

                    <button
                        type="button"
                        onClick={onClose}
                        disabled={loading}
                        className="rounded-md border px-4 py-2 text-sm font-medium hover:bg-muted"
                    >
                        Cancel
                    </button>

                    <button
                        type="submit"
                        disabled={loading || !name.trim()}
                        className="rounded-md bg-primary px-4 py-2 text-sm font-medium text-primary-foreground disabled:cursor-not-allowed disabled:opacity-50"
                    >
                        {loading
                            ? "Saving..."
                            : editing
                                ? "Save Changes"
                                : "Create Subject"}
                    </button>

                </div>

            </form>

        </dialog>
    );
}