import { post } from "./client";

import type {
    LoginRequest,
    RegisterRequest,
    TokenResponse,
} from "@/types/auth";

export function login(
    request: LoginRequest,
) {

    return post<TokenResponse>(
        "/auth/login",
        request,
    );

}

export function register(
    request: RegisterRequest,
) {

    return post<TokenResponse>(
        "/auth/register",
        request,
    );

}