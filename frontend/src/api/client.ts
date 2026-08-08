import axios from "axios";

import api from "@/lib/axios";

interface ApiErrorResponse {
    detail?: string;
    message?: string;
}

export class ApiError extends Error {
    status: number;
    detail: string;

    constructor(
        status: number,
        detail: string,
    ) {
        super(detail);

        this.name = "ApiError";
        this.status = status;
        this.detail = detail;
    }
}

function handleApiError(error: unknown): never {
    if (axios.isAxiosError<ApiErrorResponse>(error)) {
        const status = error.response?.status ?? 0;

        const detail =
            error.response?.data?.detail ??
            error.response?.data?.message ??
            error.message ??
            "An unexpected error occurred.";

        throw new ApiError(
            status,
            detail,
        );
    }

    if (error instanceof Error) {
        throw error;
    }

    throw new Error(
        "An unexpected error occurred.",
    );
}

export async function get<T>(
    url: string,
): Promise<T> {
    try {
        const response = await api.get<T>(url);

        return response.data;
    } catch (error) {
        return handleApiError(error);
    }
}

export async function post<T>(
    url: string,
    data?: unknown,
): Promise<T> {
    try {
        const response = await api.post<T>(
            url,
            data,
        );

        return response.data;
    } catch (error) {
        return handleApiError(error);
    }
}

export async function patch<T>(
    url: string,
    data?: unknown,
): Promise<T> {
    try {
        const response = await api.patch<T>(
            url,
            data,
        );

        return response.data;
    } catch (error) {
        return handleApiError(error);
    }
}

export async function del<T = void>(
    url: string,
): Promise<T> {
    try {
        const response = await api.delete<T>(url);

        return response.data;
    } catch (error) {
        return handleApiError(error);
    }
}