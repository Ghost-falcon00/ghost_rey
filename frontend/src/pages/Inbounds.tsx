import { Plus, Radio, Zap } from 'lucide-react';

export default function Inbounds() {
    const inbounds = [
        { id: 1, remark: 'VLESS Reality (Vision)', port: 443, protocol: 'vless', type: 'TCP + Reality' },
        { id: 2, remark: 'Hysteria 2', port: 8443, protocol: 'hysteria2', type: 'UDP (QUIC)' },
    ];

    return (
        <div>
            <div className="flex justify-between items-center mb-6">
                <h2 className="text-2xl font-bold text-white">Inbound Configuration</h2>
                <button className="bg-blue-600 hover:bg-blue-500 text-white px-4 py-2 rounded-lg flex items-center space-x-2 transition-colors">
                    <Plus size={20} />
                    <span>Add Inbound</span>
                </button>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {inbounds.map((inbound) => (
                    <div key={inbound.id} className="bg-slate-800 border border-slate-700 rounded-xl p-6 hover:border-slate-600 transition-colors cursor-pointer group">
                        <div className="flex justify-between items-start mb-4">
                            <div className="p-3 bg-slate-900 rounded-lg text-blue-400 group-hover:text-blue-300 group-hover:bg-blue-900/20 transition-colors">
                                <Radio size={24} />
                            </div>
                            <div className="flex space-x-2">
                                <div className="px-2 py-1 bg-green-500/20 text-green-400 text-xs rounded-full flex items-center">
                                    <Zap size={12} className="mr-1" /> Active
                                </div>
                            </div>
                        </div>

                        <h3 className="text-xl font-bold text-white mb-1">{inbound.remark}</h3>
                        <p className="text-slate-400 text-sm mb-4">{inbound.protocol.toUpperCase()} • :{inbound.port}</p>

                        <div className="border-t border-slate-700 pt-4 flex justify-between items-center text-sm text-slate-500">
                            <span>{inbound.type}</span>
                            <span className="text-blue-400 hover:underline">Edit Config</span>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}
