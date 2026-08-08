import {
    BrowserRouter,
    Navigate,
    Route,
    Routes,
} from "react-router-dom";

import AppLayout from "@/layouts/AppLayout";
import AuthLayout from "@/layouts/AuthLayout";

import DashboardPage from "@/pages/DashboardPage";
import LoginPage from "@/pages/LoginPage";
import RegisterPage from "@/pages/RegisterPage";
import StudyPage from "@/pages/StudyPage";
import SubjectsPage from "@/pages/SubjectsPage";
import GoalsPage from "@/pages/GoalsPage";
import AnalyticsPage from "@/pages/AnalyticsPage";
import SettingsPage from "@/pages/SettingsPage";
import RemindersPage from "@/pages/RemindersPage";

import ProtectedRoute from "@/components/auth/ProtectedRoute";
import PublicRoute from "@/components/auth/PublicRoute";

export default function AppRouter() {
    return (
        <BrowserRouter>

            <Routes>

                <Route element={<AuthLayout />}>

                    <Route
                        path="/login"
                        element={
                            <PublicRoute>
                                <LoginPage />
                            </PublicRoute>
                        }
                    />

                    <Route
                        path="/register"
                        element={
                            <PublicRoute>
                                <RegisterPage />
                            </PublicRoute>
                        }
                    />

                </Route>

                <Route
                    path="/"
                    element={
                        <ProtectedRoute>
                            <AppLayout />
                        </ProtectedRoute>
                    }
                >

                    <Route
                        index
                        element={<DashboardPage />}
                    />

                    <Route
                        path="study"
                        element={<StudyPage />}
                    />

                    <Route
                        path="subjects"
                        element={<SubjectsPage />}
                    />

                    <Route
                        path="goals"
                        element={<GoalsPage />}
                    />

                    <Route
                        path="analytics"
                        element={<AnalyticsPage />}
                    />

                    <Route
                        path="reminders"
                        element={<RemindersPage />}
                    />

                    <Route
                        path="settings"
                        element={<SettingsPage />}
                    />

                </Route>

                <Route
                    path="*"
                    element={<Navigate to="/" replace />}
                />

            </Routes>

        </BrowserRouter>
    );
}