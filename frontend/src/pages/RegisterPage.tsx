import RegisterForm from "@/components/auth/RegisterForm";

export default function RegisterPage() {

    return (

        <>

            <h1
                style={{
                    textAlign: "center",
                    marginBottom: 24,
                }}
            >
                Register
            </h1>

            <RegisterForm />

        </>

    );

}