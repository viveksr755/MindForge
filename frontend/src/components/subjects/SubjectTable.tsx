import {
    Archive,
    ArchiveRestore,
    Pencil,
    Trash2,
} from "lucide-react";

import type { Subject } from "@/types/subject";

interface SubjectTableProps {
    subjects: Subject[];
    onEdit: (subject: Subject) => void;
    onDelete: (subject: Subject) => void;
    onArchive: (subject: Subject) => void;
    onUnarchive: (subject: Subject) => void;
}

export default function SubjectTable({
    subjects,
    onEdit,
    onDelete,
    onArchive,
    onUnarchive,
}: SubjectTableProps) {
    return (
        <div className="overflow-hidden rounded-xl border">

            <div className="overflow-x-auto">

                <table className="w-full">

                    <thead className="border-b bg-muted/40">

                        <tr>

                            <th className="px-6 py-4 text-left text-sm font-medium">
                                Subject
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-medium">
                                Description
                            </th>

                            <th className="px-6 py-4 text-left text-sm font-medium">
                                Status
                            </th>

                            <th className="px-6 py-4 text-right text-sm font-medium">
                                Actions
                            </th>

                        </tr>

                    </thead>

                    <tbody>

                        {subjects.map((subject) => (

                            <tr
                                key={subject.id}
                                className="border-b last:border-b-0 hover:bg-muted/20"
                            >

                                <td className="px-6 py-4">

                                    <div className="flex items-center gap-3">

                                        <div
                                            className="h-3 w-3 rounded-full"
                                            style={{
                                                backgroundColor:
                                                    subject.color ?? "#6366f1",
                                            }}
                                        />

                                        <div>

                                            <p className="font-medium">
                                                {subject.name}
                                            </p>

                                            {subject.icon && (
                                                <span className="text-xs text-muted-foreground">
                                                    {subject.icon}
                                                </span>
                                            )}

                                        </div>

                                    </div>

                                </td>

                                <td className="max-w-md px-6 py-4 text-sm text-muted-foreground">

                                    {subject.description || "—"}

                                </td>

                                <td className="px-6 py-4">

                                    {subject.is_archived ? (

                                        <span className="rounded-full bg-muted px-3 py-1 text-xs font-medium">
                                            Archived
                                        </span>

                                    ) : (

                                        <span className="rounded-full bg-green-100 px-3 py-1 text-xs font-medium text-green-700">
                                            Active
                                        </span>

                                    )}

                                </td>

                                <td className="px-6 py-4">

                                    <div className="flex justify-end gap-2">

                                        <button
                                            type="button"
                                            title="Edit"
                                            onClick={() => onEdit(subject)}
                                            className="rounded-md p-2 hover:bg-muted"
                                        >
                                            <Pencil className="h-4 w-4" />
                                        </button>

                                        {subject.is_archived ? (

                                            <button
                                                type="button"
                                                title="Unarchive"
                                                onClick={() =>
                                                    onUnarchive(subject)
                                                }
                                                className="rounded-md p-2 hover:bg-muted"
                                            >
                                                <ArchiveRestore className="h-4 w-4" />
                                            </button>

                                        ) : (

                                            <button
                                                type="button"
                                                title="Archive"
                                                onClick={() =>
                                                    onArchive(subject)
                                                }
                                                className="rounded-md p-2 hover:bg-muted"
                                            >
                                                <Archive className="h-4 w-4" />
                                            </button>

                                        )}

                                        <button
                                            type="button"
                                            title="Delete"
                                            onClick={() => onDelete(subject)}
                                            className="rounded-md p-2 text-destructive hover:bg-destructive/10"
                                        >
                                            <Trash2 className="h-4 w-4" />
                                        </button>

                                    </div>

                                </td>

                            </tr>

                        ))}

                    </tbody>

                </table>

            </div>

        </div>
    );
}