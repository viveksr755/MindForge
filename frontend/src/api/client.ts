import api from "@/lib/axios";

export async function get<T>(
    url: string,
) {

    const response = await api.get<T>(url);

    return response.data;
}

export async function post<T>(
    url: string,
    data?: unknown,
) {

    const response = await api.post<T>(
        url,
        data,
    );

    return response.data;
}

export async function patch<T>(
    url: string,
    data?: unknown,
) {

    const response = await api.patch<T>(
        url,
        data,
    );

    return response.data;
}

export async function del(
    url: string,
) {

    await api.delete(url);
}