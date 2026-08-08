import { BookOpen } from "lucide-react";

interface EmptySubjectsProps {
    onAdd: () => void;
}

export default function EmptySubjects({
    onAdd,
}: EmptySubjectsProps) {
    return (
        <div className="flex flex-col items-center justify-center rounded-xl border border-dashed p-12 text-center">

            <div className="mb-4 rounded-full bg-primary/10 p-4">
                <BookOpen className="h-8 w-8 text-primary" />
            </div>

            <h2 className="text-xl font-semibold">
                No subjects yet
            </h2>

            <p className="mt-2 max-w-md text-sm text-muted-foreground">
                Create your first subject to start organizing
                your study sessions.
            </p>

            <button
                type="button"
                onClick={onAdd}
                className="mt-6 rounded-md bg-primary px-4 py-2 text-sm font-medium text-primary-foreground transition-opacity hover:opacity-90"
            >
                Add Subject
            </button>

        </div>
    );
}