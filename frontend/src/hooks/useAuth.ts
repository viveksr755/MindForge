import { login } from "@/api/auth";

import { useAuthStore } from "@/store/authStore";

import type {
    LoginRequest,
} from "@/types/auth";

export function useAuth() {

    const auth =
        useAuthStore();

    async function signIn(
        request: LoginRequest,
    ) {

        const response =
            await login(request);

        auth.login(

            response.access_token,

            response.refresh_token,

        );

        return response;

    }

    return {

        signIn,

        logout: auth.logout,

        isAuthenticated:
            auth.isAuthenticated,

        user: auth.user,

    };

}