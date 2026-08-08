import { useState } from "react";
import { useNavigate } from "react-router-dom";

import { useAuth } from "@/hooks/useAuth";

import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";

export default function LoginForm() {

    const navigate = useNavigate();

    const { signIn } = useAuth();

    const [username, setUsername] = useState("");

    const [password, setPassword] = useState("");

    const [loading, setLoading] = useState(false);

    async function handleSubmit(
        event: React.FormEvent<HTMLFormElement>,
    ) {

        event.preventDefault();

        try {

            setLoading(true);

            await signIn({

                username,

                password,

            });

            navigate("/");

        } catch (error) {

            console.error(error);

            alert("Invalid username or password.");

        } finally {

            setLoading(false);

        }

    }

    return (

        <form
            onSubmit={handleSubmit}
            className="space-y-6"
        >

            <div className="space-y-2">

                <Label htmlFor="username">
                    Username
                </Label>

                <Input
                    id="username"
                    placeholder="Enter your username"
                    value={username}
                    onChange={(e) =>
                        setUsername(e.target.value)
                    }
                />

            </div>

            <div className="space-y-2">

                <Label htmlFor="password">
                    Password
                </Label>

                <Input
                    id="password"
                    type="password"
                    placeholder="Enter your password"
                    value={password}
                    onChange={(e) =>
                        setPassword(e.target.value)
                    }
                />

            </div>

            <Button
                type="submit"
                className="w-full"
                disabled={loading}
            >

                {loading
                    ? "Signing In..."
                    : "Sign In"}

            </Button>

        </form>

    );

}