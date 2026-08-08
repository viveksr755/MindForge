import UserMenu from "./UserMenu";

interface HeaderProps {
    title: string;
}

export default function Header({
    title,
}: HeaderProps) {
    return (
        <header className="flex h-16 items-center justify-between border-b bg-background px-8">

            <h1 className="text-2xl font-bold">
                {title}
            </h1>

            <UserMenu />

        </header>
    );
}