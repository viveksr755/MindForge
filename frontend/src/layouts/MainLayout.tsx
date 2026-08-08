import { Outlet, useLocation } from "react-router-dom";

import Sidebar from "@/components/common/Sidebar";
import Header from "@/components/common/Header";

import { navigation } from "@/routes/navigation";

export default function MainLayout() {
    const location = useLocation();

    const current = navigation.find((item) => {
    return item.href === location.pathname;
});

    return (
        <div className="flex h-screen bg-muted/30">

            <Sidebar />

            <div className="flex flex-1 flex-col overflow-hidden">

                <Header
                    title={current?.title ?? "MindForge"}
                />

                <main className="flex-1 overflow-auto p-8">

                    <Outlet />

                </main>

            </div>

        </div>
    );
}