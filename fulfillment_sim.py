import numpy as np
class FulfillmentCenter:
    def __init__(s,n_pickers=5,n_packers=3,pick_rate=60,pack_rate=40):
        s.n_pickers=n_pickers; s.n_packers=n_packers
        s.pick_rate=pick_rate; s.pack_rate=pack_rate
    def simulate(s,n_orders=500,seed=42):
        rng=np.random.default_rng(seed)
        items_per_order=rng.poisson(3,n_orders)+1
        arrivals=np.cumsum(rng.exponential(1.0,n_orders))
        pick_times=items_per_order/s.pick_rate*60
        pack_times=items_per_order/s.pack_rate*60
        pick_done=np.zeros(n_orders); pack_done=np.zeros(n_orders)
        picker_avail=np.zeros(s.n_pickers); packer_avail=np.zeros(s.n_packers)
        for i in range(n_orders):
            p=np.argmin(picker_avail); start=max(arrivals[i],picker_avail[p])
            pick_done[i]=start+pick_times[i]; picker_avail[p]=pick_done[i]
            pk=np.argmin(packer_avail); ps=max(pick_done[i],packer_avail[pk])
            pack_done[i]=ps+pack_times[i]; packer_avail[pk]=pack_done[i]
        cycle=pack_done-arrivals
        return {"avg_cycle_min":round(np.mean(cycle),1),"p95_cycle_min":round(np.percentile(cycle,95),1),"throughput_per_hr":round(n_orders/(pack_done[-1]/60),1)}
if __name__=="__main__": print(FulfillmentCenter().simulate())
