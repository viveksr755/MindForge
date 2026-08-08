import {
    LayoutDashboard,
    Timer,
    BookOpen,
    Target,
    BarChart3,
    Bell,
    Settings,
} from "lucide-react";

import Logo from "./Logo";
import SidebarItem from "./SidebarItem";

export default function Sidebar() {
    return (
        <aside className="flex h-screen w-64 flex-col border-r bg-background">

            <Logo />

            <nav className="flex flex-1 flex-col gap-2 p-4">

                <SidebarItem
                    title="Dashboard"
                    to="/"
                    icon={LayoutDashboard}
                />

                <SidebarItem
                    title="Study Timer"
                    to="/study"
                    icon={Timer}
                />

                <SidebarItem
                    title="Subjects"
                    to="/subjects"
                    icon={BookOpen}
                />

                <SidebarItem
                    title="Goals"
                    to="/goals"
                    icon={Target}
                />

                <SidebarItem
                    title="Analytics"
                    to="/analytics"
                    icon={BarChart3}
                />

                <SidebarItem
                    title="Reminders"
                    to="/reminders"
                    icon={Bell}
                />

                <SidebarItem
                    title="Settings"
                    to="/settings"
                    icon={Settings}
                />

            </nav>

        </aside>
    );
}