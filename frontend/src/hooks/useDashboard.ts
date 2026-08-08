import { useQuery } from "@tanstack/react-query";

import { get } from "@/api/client";

export interface DashboardResponse {

    today_minutes: number;

    today_goal_minutes: number;

    today_progress_percent: number;

    week_minutes: number;

    month_minutes: number;

    total_sessions: number;

    completed_sessions: number;

    running_session: boolean;

    subjects: {

        subject_id: string;

        subject_name: string;

        total_minutes: number;

    }[];

}

export function useDashboard() {

    return useQuery({

        queryKey: ["dashboard"],

        queryFn: () =>
            get<DashboardResponse>("/dashboard"),

    });

}