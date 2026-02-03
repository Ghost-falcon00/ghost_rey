import { Cpu, HardDrive, Activity, Users } from 'lucide-react';

const StatCard = ({ title, value, icon: Icon, color }: any) => (
    <div className="bg-slate-800 border border-slate-700 p-6 rounded-xl relative overflow-hidden group">
        <div className={`absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity ${color}`}>
            <Icon size={64} />
        </div>
        <div className="relative z-10">
            <div className="flex items-center space-x-3 mb-2">
                <div className={`p-2 rounded-lg ${color} bg-opacity-20 text-white`}>
                    <Icon size={20} />
                </div>
                <span className="text-slate-400">{title}</span>
            </div>
            <div className="text-3xl font-bold text-white">{value}</div>
        </div>
    </div>
);

export default function Dashboard() {
    return (
        <div>
            <h2 className="text-2xl font-bold text-white mb-6">System Overview</h2>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
                <StatCard title="Total Users" value="1,234" icon={Users} color="bg-blue-500 text-blue-400" />
                <StatCard title="Active Connections" value="856" icon={Activity} color="bg-green-500 text-green-400" />
                <StatCard title="CPU Usage" value="45%" icon={Cpu} color="bg-orange-500 text-orange-400" />
                <StatCard title="Memory Usage" value="2.4 GB" icon={HardDrive} color="bg-purple-500 text-purple-400" />
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div className="bg-slate-800 border border-slate-700 rounded-xl p-6 h-64 flex items-center justify-center text-slate-500">
                    Chart Placeholder: Traffic History
                </div>
                <div className="bg-slate-800 border border-slate-700 rounded-xl p-6 h-64 flex items-center justify-center text-slate-500">
                    Chart Placeholder: Protocol Distribution
                </div>
            </div>
        </div>
    );
}
