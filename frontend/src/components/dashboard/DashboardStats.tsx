import {
    Clock3,
    Flame,
    Target,
    BookOpen,
} from "lucide-react";

import StatCard from "./StatCard";

export default function DashboardStats() {
    return (

        <section className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">

            <StatCard
                title="Today's Study"
                value="0 min"
                subtitle="Goal 120 min"
                icon={Clock3}
            />

            <StatCard
                title="Current Streak"
                value="0"
                subtitle="days"
                icon={Flame}
            />

            <StatCard
                title="Today's Goal"
                value="0%"
                subtitle="completed"
                icon={Target}
            />

            <StatCard
                title="Subjects"
                value="0"
                subtitle="tracked"
                icon={BookOpen}
            />

        </section>

    );
}