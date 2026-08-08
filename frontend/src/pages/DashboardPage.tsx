import {
    DashboardStats,
    QuickActions,
} from "@/components/dashboard";

import RunningSession from "@/components/dashboard/RunningSession";
import SubjectProgress from "@/components/dashboard/SubjectProgress";
import RecentSessions from "@/components/dashboard/RecentSessions";

export default function DashboardPage() {

    return (

        <div className="space-y-8">

            <div>

                <h1 className="text-3xl font-bold">

                    Dashboard

                </h1>

                <p className="text-muted-foreground">

                    Welcome back. Stay consistent today.

                </p>

            </div>

            <DashboardStats />

            <QuickActions />

            <div className="grid gap-6 xl:grid-cols-2">

                <RunningSession />

                <SubjectProgress />

            </div>

            <RecentSessions />

        </div>

    );

}