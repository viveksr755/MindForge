import { Button } from "@/components/ui/button";
import { DashboardCard } from ".";

export default function RunningSession() {
    return (
        <DashboardCard title="Current Study Session">

            <div className="space-y-6">

                <div>

                    <p className="text-sm text-muted-foreground">
                        Subject
                    </p>

                    <h3 className="text-xl font-semibold">
                        Python
                    </h3>

                </div>

                <div>

                    <p className="text-sm text-muted-foreground">
                        Topic
                    </p>

                    <p>
                        FastAPI Authentication
                    </p>

                </div>

                <div>

                    <p className="text-4xl font-bold">
                        00:00:00
                    </p>

                </div>

                <div className="flex gap-3">

                    <Button>
                        Pause
                    </Button>

                    <Button variant="destructive">
                        Stop
                    </Button>

                </div>

            </div>

        </DashboardCard>
    );
}