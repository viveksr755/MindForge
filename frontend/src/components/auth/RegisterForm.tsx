import { useState } from "react";

export default function RegisterForm() {

    const [username, setUsername] = useState("");

    const [email, setEmail] = useState("");

    const [password, setPassword] = useState("");

    async function handleSubmit(
        e: React.FormEvent,
    ) {

        e.preventDefault();

        console.log({
            username,
            email,
            password,
        });

    }

    return (

        <form onSubmit={handleSubmit}>

            <div>

                <label>Username</label>

                <input
                    value={username}
                    onChange={(e) =>
                        setUsername(e.target.value)
                    }
                />

            </div>

            <div>

                <label>Email</label>

                <input
                    type="email"
                    value={email}
                    onChange={(e) =>
                        setEmail(e.target.value)
                    }
                />

            </div>

            <div>

                <label>Password</label>

                <input
                    type="password"
                    value={password}
                    onChange={(e) =>
                        setPassword(e.target.value)
                    }
                />

            </div>

            <button type="submit">

                Register

            </button>

        </form>

    );

}