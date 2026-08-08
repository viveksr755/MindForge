import { Outlet } from "react-router-dom";

export default function AppLayout() {

    return (

        <div
            style={{
                padding: "24px",
            }}
        >

            <h2>MindForge</h2>

            <hr />

            <Outlet />

        </div>

    );

}