## D24

| Scenario | Model | Provider manages | User manages |
|---|---|---|---|
| (a) Google Docs, Zoom | **SaaS** | Everything: application, data storage, runtime, OS, servers, network | Only uses the app and its own content (documents, meetings) |
| (b) Firebase backend | **PaaS** | Servers, OS, runtime, database service, scaling | Application code and data |
| (c) Amazon EC2 VMs | **IaaS** | Physical hardware, network, storage, virtualization (hypervisor) | OS, middleware, software, applications and data |

## D25

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 206" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="20" y="6" width="100" height="104" rx="8" fill="none" stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="5 3"/><text x="70" y="21" font-size="11" text-anchor="middle" fill="#1e3a8a">VM 1 (Lab 1)</text><rect x="28" y="28" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="70.0" y="47.0" font-size="11" text-anchor="middle" fill="#101828">Applications</text><rect x="28" y="68" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="70.0" y="87.0" font-size="11" text-anchor="middle" fill="#101828">Guest OS</text><rect x="130" y="6" width="100" height="104" rx="8" fill="none" stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="5 3"/><text x="180" y="21" font-size="11" text-anchor="middle" fill="#1e3a8a">VM 2 (Lab 2)</text><rect x="138" y="28" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="47.0" font-size="11" text-anchor="middle" fill="#101828">Applications</text><rect x="138" y="68" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="87.0" font-size="11" text-anchor="middle" fill="#101828">Guest OS</text><rect x="240" y="6" width="100" height="104" rx="8" fill="none" stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="5 3"/><text x="290" y="21" font-size="11" text-anchor="middle" fill="#1e3a8a">VM 3 (Lab 3)</text><rect x="248" y="28" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="290.0" y="47.0" font-size="11" text-anchor="middle" fill="#101828">Applications</text><rect x="248" y="68" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="290.0" y="87.0" font-size="11" text-anchor="middle" fill="#101828">Guest OS</text><rect x="20" y="120" width="320" height="34" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="141.0" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Hypervisor (Type 1)</text><rect x="20" y="164" width="320" height="34" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="185.0" font-size="11" text-anchor="middle" fill="#101828">Physical hardware: CPU, RAM, disk, network</text></svg>
```
*Figure: Three isolated lab environments (VMs) on one physical server.*

- **Role of the hypervisor:** it creates and runs the VMs, **shares the physical CPU, memory, disk and network** among them and **keeps them isolated**, so a crash in one lab does not affect the others.
- **Type 1 (bare-metal)** in a data center: it runs directly on the hardware with no host OS, so it is **faster, more secure and more reliable** (e.g. VMware ESXi, Xen, KVM, Hyper-V).

## D26

**Containers.** They start in seconds and use little memory.

| | Container | Virtual machine |
|---|---|---|
| OS | **Shares the host OS kernel** | Each VM has its **own guest OS** |
| Start-up time | **Seconds (or less)** | Minutes (OS must boot) |
| Memory/size | **MBs**, so 50 fit easily | GBs each |

## D27

**Map** (each line → (word, 1)):
- Line 1: (cat, 1), (dog, 1), (cat, 1)
- Line 2: (dog, 1), (bird, 1)
- Line 3: (cat, 1), (bird, 1), (bird, 1)

**Shuffle** (group by key): (bird, [1, 1, 1]), (cat, [1, 1, 1]), (dog, [1, 1])

**Reduce** (sum the list): **(bird, 3), (cat, 3), (dog, 2)** (total 8 words).

**Batch processing:** MapReduce processes a large, **already stored** dataset as one job; the output is produced only **after the whole job finishes**, not in real time as data arrives.

## D28

**(a)** The job finishes when its slowest task finishes: $\max(10, 12, 11, 40) =$ **40 minutes**. The slow task is called a **straggler**.

**(b)** Backup on A: starts at 12, ends at $12 + 10 = 22$. The first copy to finish is used and the other is killed, so the job finishes at **22 minutes**. **Time saved $= 40 - 22 = 18$ minutes.**

**(c)** Any one: **LATE scheduler** (back up the task with the longest estimated time left, only on fast nodes), **blacklisting** slow nodes, heterogeneity-aware scheduling (give fast nodes more work), or splitting the work into smaller tasks.

## D29

**(a)** Server bandwidth $= 40 \times 1 = 40$ Gbps; uplink $= 10$ Gbps. Oversubscription $= 40 : 10 =$ **4 : 1**.

**(b)** $10 \text{ Gbps} / 40 =$ **0.25 Gbps = 250 Mbps** per server.

**(c)** An uplink of **40 Gbps** (e.g. 4 × 10 Gbps) gives **1 : 1**, i.e. no oversubscription.

## D30

**(a)** Blocks $= 1024 / 128 =$ **8 blocks**.

**(b)** Replicas $= 8 \times 3 =$ **24 block replicas**.

**(c)** Raw storage $= 1024 \times 3 = 3072$ MB **= 3 GB**.

**(d)** **2 machines.** Every block has 3 copies on 3 different machines, so if any 2 machines fail, at least **one copy of every block survives** and the file can still be read (HDFS then re-creates the missing copies). If 3 machines fail, a block whose 3 copies were all on them could be lost.
