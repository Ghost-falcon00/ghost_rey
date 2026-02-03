import { useState } from 'react';
import { Plus, Search, MoreVertical } from 'lucide-react';

export default function Users() {
    const [users, setUsers] = useState([
        { id: 1, username: 'admin', traffic: '12 GB / Unlimited', status: 'Active' },
        { id: 2, username: 'test_user', traffic: '2 GB / 50 GB', status: 'Active' },
    ]);

    return (
        <div>
            <div className="flex justify-between items-center mb-6">
                <h2 className="text-2xl font-bold text-white">User Management</h2>
                <button className="bg-blue-600 hover:bg-blue-500 text-white px-4 py-2 rounded-lg flex items-center space-x-2 transition-colors">
                    <Plus size={20} />
                    <span>Add User</span>
                </button>
            </div>

            <div className="bg-slate-800 border border-slate-700 rounded-xl overflow-hidden">
                <div className="p-4 border-b border-slate-700 flex items-center space-x-4">
                    <div className="relative flex-1 max-w-sm">
                        <Search className="absolute left-3 top-2.5 text-slate-500" size={18} />
                        <input
                            type="text"
                            placeholder="Search users..."
                            className="w-full bg-slate-900 border border-slate-700 rounded-lg py-2 pl-10 text-white focus:outline-none focus:border-blue-500"
                        />
                    </div>
                </div>

                <table className="w-full text-left text-slate-300">
                    <thead className="bg-slate-900/50 text-slate-400 text-sm uppercase">
                        <tr>
                            <th className="p-4">ID</th>
                            <th className="p-4">Username</th>
                            <th className="p-4">Traffic Usage</th>
                            <th className="p-4">Status</th>
                            <th className="p-4 text-right">Actions</th>
                        </tr>
                    </thead>
                    <tbody className="divide-y divide-slate-700">
                        {users.map((user) => (
                            <tr key={user.id} className="hover:bg-slate-700/50 transition-colors">
                                <td className="p-4">#{user.id}</td>
                                <td className="p-4 font-medium text-white">{user.username}</td>
                                <td className="p-4">{user.traffic}</td>
                                <td className="p-4">
                                    <span className="px-2 py-1 bg-green-500/20 text-green-400 text-xs rounded-full">
                                        {user.status}
                                    </span>
                                </td>
                                <td className="p-4 text-right">
                                    <button className="p-2 hover:bg-slate-700 rounded-full text-slate-400 hover:text-white">
                                        <MoreVertical size={18} />
                                    </button>
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
}
