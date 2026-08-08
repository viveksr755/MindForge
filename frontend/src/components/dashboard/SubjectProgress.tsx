import { Progress } from "../ui/progress";
import { DashboardCard } from ".";

const subjects = [

    {
        name: "Python",
        minutes: 520,
        progress: 86,
    },

    {
        name: "DSA",
        minutes: 380,
        progress: 63,
    },

    {
        name: "Machine Learning",
        minutes: 180,
        progress: 30,
    },

];

export default function SubjectProgress() {
    return (

        <DashboardCard title="Subjects">

            <div className="space-y-5">

                {subjects.map(subject => (

                    <div key={subject.name}>

                        <div className="mb-2 flex justify-between">

                            <span className="font-medium">
                                {subject.name}
                            </span>

                            <span className="text-sm text-muted-foreground">
                                {subject.minutes} min
                            </span>

                        </div>

                        <Progress value={subject.progress} />

                    </div>

                ))}

            </div>

        </DashboardCard>

    );
}