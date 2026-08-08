import { DashboardCard } from ".";

const sessions = [

    {
        subject: "Python",
        topic: "FastAPI",
        duration: "90 min",
    },

    {
        subject: "DSA",
        topic: "Binary Search",
        duration: "60 min",
    },

    {
        subject: "SQL",
        topic: "Joins",
        duration: "45 min",
    },

];

export default function RecentSessions() {

    return (

        <DashboardCard title="Recent Sessions">

            <div className="space-y-4">

                {sessions.map((session, index) => (

                    <div
                        key={index}
                        className="flex justify-between border-b pb-3 last:border-none"
                    >

                        <div>

                            <p className="font-medium">
                                {session.subject}
                            </p>

                            <p className="text-sm text-muted-foreground">
                                {session.topic}
                            </p>

                        </div>

                        <span className="text-sm">

                            {session.duration}

                        </span>

                    </div>

                ))}

            </div>

        </DashboardCard>

    );
}