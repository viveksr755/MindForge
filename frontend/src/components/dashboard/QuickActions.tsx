import { Button } from "@/components/ui/button";

export default function QuickActions() {

    return (

        <div className="flex flex-wrap gap-4">

            <Button>
                Start Study
            </Button>

            <Button variant="secondary">
                Add Subject
            </Button>

            <Button variant="outline">
                Add Goal
            </Button>

        </div>

    );

}