import {
    Avatar,
    AvatarFallback,
} from "@/components/ui/avatar";

export default function UserMenu() {
    return (
        <div className="flex items-center gap-3">

            <Avatar>

                <AvatarFallback>
                    VS
                </AvatarFallback>

            </Avatar>

            <div>

                <p className="font-medium">
                    Vivek
                </p>

                <p className="text-sm text-muted-foreground">
                    Senior Learner
                </p>

            </div>

        </div>
    );
}