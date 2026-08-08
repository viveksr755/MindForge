import { NavLink } from "react-router-dom";
import type { LucideIcon } from "lucide-react";

interface SidebarItemProps {
    title: string;
    to: string;
    icon: LucideIcon;
}

export default function SidebarItem({
    title,
    to,
    icon: Icon,
}: SidebarItemProps) {
    return (
        <NavLink
            to={to}
            className={({ isActive }) =>
                `flex items-center gap-3 rounded-lg px-3 py-2 transition-colors ${
                    isActive
                        ? "bg-primary text-primary-foreground"
                        : "hover:bg-muted"
                }`
            }
        >
            <Icon className="h-5 w-5" />
            {title}
        </NavLink>
    );
}