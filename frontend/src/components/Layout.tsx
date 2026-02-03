import { Link, Outlet, useLocation } from 'react-router-dom';
import { LayoutDashboard, Radio, Users, Settings, LogOut } from 'lucide-react';
import clsx from 'clsx';
import { useAuth } from '../context/AuthContext';

export default function Layout() {
    const location = useLocation();
    const { logout } = useAuth();

    const navItems = [
        { name: 'Dashboard', icon: LayoutDashboard, path: '/' },
        { name: 'Inbounds', icon: Radio, path: '/inbounds' },
        { name: 'Users', icon: Users, path: '/users' },
    ];

    return (
        <div className="flex h-screen bg-slate-900 text-white">
            {/* Sidebar */}
            <aside className="w-64 bg-slate-800 p-6 flex flex-col">
                <h1 className="text-2xl font-bold mb-8 text-blue-400">XRey Panel</h1>

                <nav className="flex-1 space-y-2">
                    {navItems.map((item) => (
                        <Link
                            key={item.path}
                            to={item.path}
                            className={clsx(
                                "flex items-center space-x-3 p-3 rounded-lg transition-colors",
                                location.pathname === item.path
                                    ? "bg-blue-600 text-white"
                                    : "text-slate-400 hover:bg-slate-700 hover:text-white"
                            )}
                        >
                            <item.icon size={20} />
                            <span>{item.name}</span>
                        </Link>
                    ))}
                </nav>

                <button
                    onClick={logout}
                    className="flex items-center space-x-3 p-3 text-slate-400 hover:text-red-400 transition-colors"
                >
                    <LogOut size={20} />
                    <span>Logout</span>
                </button>
            </aside>

            {/* Main Content */}
            <main className="flex-1 overflow-auto bg-slate-900 p-8">
                <Outlet />
            </main>
        </div>
    );
}
