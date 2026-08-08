import LoginForm from "@/components/auth/LoginForm";

import {
    Card,
    CardContent,
    CardDescription,
    CardHeader,
    CardTitle,
} from "@/components/ui/card";

export default function LoginPage() {
    return (
        <Card className="w-full max-w-md shadow-xl">

            <CardHeader>

                <CardTitle className="text-3xl text-center">
                    MindForge
                </CardTitle>

                <CardDescription className="text-center">
                    Sign in to continue your learning journey.
                </CardDescription>

            </CardHeader>

            <CardContent>

                <LoginForm />

            </CardContent>

        </Card>
    );
}