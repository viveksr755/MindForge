import { BrainCircuit } from "lucide-react";

export default function Logo() {
    return (
        <div className="flex items-center gap-3 px-4 py-4">
            <BrainCircuit className="h-8 w-8 text-violet-600" />
            <div>
                <h1 className="text-xl font-bold">MindForge</h1>
                <p className="text-xs text-muted-foreground">
                    Build Every Day
                </p>
            </div>
        </div>
    );
}