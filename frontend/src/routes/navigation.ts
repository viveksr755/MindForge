import {
    BarChart3,
    Bell,
    BookOpen,
    LayoutDashboard,
    Settings,
    Target,
    Timer,
} from "lucide-react";

export const navigation = [

    {
        title: "Dashboard",
        href: "/",
        icon: LayoutDashboard,
    },

    {
        title: "Study Timer",
        href: "/study",
        icon: Timer,
    },

    {
        title: "Subjects",
        href: "/subjects",
        icon: BookOpen,
    },

    {
        title: "Goals",
        href: "/goals",
        icon: Target,
    },

    {
        title: "Analytics",
        href: "/analytics",
        icon: BarChart3,
    },

    {
        title: "Reminders",
        href: "/reminders",
        icon: Bell,
    },

    {
        title: "Settings",
        href: "/settings",
        icon: Settings,
    },

];