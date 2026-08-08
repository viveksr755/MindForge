import { create } from "zustand";

interface User {

    id: string;

    username: string;

    email: string;

}

interface AuthState {

    accessToken: string | null;

    refreshToken: string | null;

    user: User | null;

    isAuthenticated: boolean;

    login: (
        accessToken: string,
        refreshToken: string,
        user?: User | null,
    ) => void;

    logout: () => void;

    setUser: (
        user: User,
    ) => void;

    updateAccessToken: (
        accessToken: string,
    ) => void;

}

export const useAuthStore = create<AuthState>((set) => ({

    accessToken: localStorage.getItem(
        "access_token",
    ),

    refreshToken: localStorage.getItem(
        "refresh_token",
    ),

    user: null,

    isAuthenticated:
        !!localStorage.getItem("access_token"),

    login: (
        accessToken,
        refreshToken,
        user = null,
    ) => {

        localStorage.setItem(
            "access_token",
            accessToken,
        );

        localStorage.setItem(
            "refresh_token",
            refreshToken,
        );

        set({

            accessToken,

            refreshToken,

            user,

            isAuthenticated: true,

        });

    },

    logout: () => {

        localStorage.removeItem(
            "access_token",
        );

        localStorage.removeItem(
            "refresh_token",
        );

        set({

            accessToken: null,

            refreshToken: null,

            user: null,

            isAuthenticated: false,

        });

    },

    setUser: (
        user,
    ) => {

        set({
            user,
        });

    },

    updateAccessToken: (
        accessToken,
    ) => {

        localStorage.setItem(
            "access_token",
            accessToken,
        );

        set({
            accessToken,
        });

    },

}));