# BLOCK 4 (Part 4, Cloud): Cloud, Virtualization, MapReduce and Data Centers

## 4.1 Cloud Service Models, Virtualization and Containers

### Key ideas
- **Cloud computing:** on-demand computing resources (servers, storage, software) over the Internet, pay-as-you-go.
- **SaaS (Software as a Service):** a ready application used over the Internet; the **provider manages everything**, the user only uses it (Google Docs, Zoom, Gmail).
- **PaaS (Platform as a Service):** a platform to deploy code; the **provider manages servers, OS and runtime**, the user manages **code and data** (Firebase, Google App Engine, Heroku).
- **IaaS (Infrastructure as a Service):** rented virtual machines, storage and network; the **provider manages the physical hardware and virtualization**, the user manages **OS, middleware, apps and data** (Amazon EC2).
- **Virtualization:** running several isolated **virtual machines (VMs)** on one physical machine.
- **Hypervisor (VMM):** software that creates and runs VMs, shares CPU/memory/I/O among them and keeps them isolated.
- **Type 1 (bare-metal):** runs directly on hardware; fast and secure; used in data centers (VMware ESXi, Xen, KVM, Hyper-V). **Type 2 (hosted):** runs on top of a host OS (VirtualBox, VMware Workstation).
- **Container:** an isolated user-space instance that **shares the host OS kernel** (Docker); lightweight (MB), starts in seconds.

### VM vs container
| | Virtual machine | Container |
|---|---|---|
| OS | Own full guest OS | Shares host OS kernel |
| Size | GBs | MBs |
| Start time | Minutes | Seconds or less |
| Isolation | Strong (hardware level) | Weaker (process level) |

## 4.2 MapReduce and Slow Tasks (Stragglers)

### Key ideas
- **MapReduce:** a programming model for processing huge data in parallel on a cluster.
- **Map:** each mapper reads part of the input and emits **(key, value)** pairs, e.g. (word, 1).
- **Shuffle (and sort):** all pairs with the **same key are grouped** and sent to the same reducer: (key, [v1, v2, …]).
- **Reduce:** combines the values of each key, e.g. sums them → (word, count).
- **Batch processing:** a large, stored dataset is processed as one job, and the output appears only **after the whole job finishes** (not real-time).
- **Straggler:** a task that runs much slower than the others (slow/overloaded node); the job finishes only when the **slowest task** finishes.
- **Speculative execution:** start a **backup copy** of a slow task on an idle/fast node; use whichever copy finishes first and kill the other.
- **Other techniques:** LATE scheduler (back up the task with the longest estimated time left, on a fast node), blacklisting slow nodes, heterogeneity-aware scheduling, splitting work into smaller tasks.

### Formula
Job time $= \max(\text{task times})$; with a backup: slow task time $= \min(\text{original},\ \text{backup start} + \text{backup duration})$.

## 4.3 Data Center Network and HDFS

### Key ideas
- **Top-of-Rack (ToR) switch:** the switch at the top of each rack that connects all servers in that rack and links them via an **uplink** to the aggregation layer.
- **Oversubscription ratio:** total server (downlink) bandwidth ÷ uplink bandwidth; 1:1 = no oversubscription (full bandwidth).
- When all servers send out of the rack together, each gets **uplink ÷ number of servers**.
- **HDFS (Hadoop Distributed File System):** stores a big file split into large **blocks** (default **128 MB**) across many machines.
- **Replication factor:** number of copies of each block (default **3**), kept on different machines/racks.
- **Fault tolerance:** with $r$ copies on $r$ different machines, any $r - 1$ machines can fail without losing data; HDFS re-replicates lost copies.

### Formulas
| Quantity | Formula |
|---|---|
| Oversubscription | $\dfrac{\text{servers} \times \text{link speed}}{\text{uplink}}$ |
| Blocks | $\lceil \text{file size} / \text{block size} \rceil$ |
| Replicas | blocks × replication factor |
| Raw storage | file size × replication factor |
| Machines that may fail | replication factor − 1 |

## 🏁 Final-Check Checklist
- [ ] −45 → sign-magnitude 10101101, two's complement 11010011; 10110100 = −76, 01111111 = +127; range −128 to +127; sign-extend by copying the sign bit (1.1)
- [ ] 37 − 59 = 37 + (−59) = 11101010 = −22 (1.2)
- [ ] Overflow only when two same-sign numbers give the opposite sign (100 + 50 overflows) (1.2)
- [ ] Draw add/subtract hardware: A, B, complementer, switch, adder, OF flag (1.2)
- [ ] Shift-and-add table for 1011 × 1101 = 10001111 (143) (1.3)
- [ ] Four instruction elements; 3/2/1/0-address programs for X = (A + B) × C − D (3, 4, 5, 8 instructions); 64 opcodes, 9-bit (512) and 6-bit (64) addresses (2.1)
- [ ] Operation categories table; ISZ loop with R1 = −3: ADD A runs 3 times, final R1 = 0 (2.2)
- [ ] User-visible vs invisible registers; Z/N trace: after SUB R1 = 0, so Z = 1, N = 0 (2.3)
- [ ] Instruction cycle state diagram; fetch steps PC → MAR → MBR → IR, PC = 301; indirect = 3 accesses (3.1)
- [ ] Interrupt cycle: save PC 450 at 2000, load handler address into PC (3.1)
- [ ] 6-stage pipeline table: 10 vs 30 cycles, speed-up 3; branch: target FI at cycle 8, 4 discarded, 4 lost (3.2)
- [ ] Hazards: data → forwarding, control → prediction, structural → separate memories (3.2)
- [ ] Exception vs interrupt; RISC vs CISC table (3.3)
- [ ] SaaS/PaaS/IaaS who manages what; hypervisor diagram, Type 1; containers vs VMs (4.1)
- [ ] MapReduce word count (bird 3, cat 3, dog 2); straggler 40 → 22 min, saved 18 (4.2)
- [ ] ToR 4:1, 250 Mbps, 40 Gbps uplink; HDFS 8 blocks, 24 replicas, 3 GB, 2 machines (4.3)
