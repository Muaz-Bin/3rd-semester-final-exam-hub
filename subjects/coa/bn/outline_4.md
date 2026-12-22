# BLOCK 4 (Part 4, Cloud): Cloud, Virtualization, MapReduce and Data Centers

## 4.1 Cloud Service Model, Virtualization ও Container

### মূল ধারণা
- **Cloud computing:** Internet-এর মাধ্যমে চাহিদামতো computing সম্পদ (server, storage, software) ব্যবহার, যতটুকু ব্যবহার ততটুকু খরচ।
- **SaaS (Software as a Service):** Internet-এ ব্যবহারের জন্য তৈরি application; **provider সবকিছু সামলায়**, ব্যবহারকারী শুধু ব্যবহার করে (Google Docs, Zoom, Gmail)।
- **PaaS (Platform as a Service):** code deploy করার platform; **provider server, OS ও runtime সামলায়**, ব্যবহারকারী সামলায় **code ও data** (Firebase, Google App Engine, Heroku)।
- **IaaS (Infrastructure as a Service):** ভাড়া নেওয়া virtual machine, storage ও network; **provider ভৌত hardware ও virtualization সামলায়**, ব্যবহারকারী সামলায় **OS, middleware, app ও data** (Amazon EC2)।
- **Virtualization:** একটি ভৌত machine-এ কয়েকটি আলাদা ও বিচ্ছিন্ন **virtual machine (VM)** চালানো।
- **Hypervisor (VMM):** যে software VM তৈরি করে ও চালায়, তাদের মধ্যে CPU/memory/I/O ভাগ করে দেয় এবং তাদের বিচ্ছিন্ন রাখে।
- **Type 1 (bare-metal):** সরাসরি hardware-এর উপর চলে; দ্রুত ও নিরাপদ; data center-এ ব্যবহৃত (VMware ESXi, Xen, KVM, Hyper-V)। **Type 2 (hosted):** একটি host OS-এর উপর চলে (VirtualBox, VMware Workstation)।
- **Container:** একটি বিচ্ছিন্ন user-space instance যা **host OS-এর kernel ভাগ করে নেয়** (Docker); হালকা (MB), কয়েক সেকেন্ডে চালু হয়।

### VM বনাম container
| | Virtual machine | Container |
|---|---|---|
| OS | নিজস্ব পূর্ণ guest OS | Host OS-এর kernel ভাগ করে |
| আকার | GB | MB |
| চালু হতে সময় | কয়েক মিনিট | কয়েক সেকেন্ড বা কম |
| বিচ্ছিন্নতা | শক্তিশালী (hardware স্তরে) | দুর্বল (process স্তরে) |

## 4.2 MapReduce ও ধীর Task (Straggler)

### মূল ধারণা
- **MapReduce:** একটি cluster-এ বিশাল data সমান্তরালে প্রক্রিয়া করার programming model।
- **Map:** প্রতিটি mapper input-এর একটি অংশ পড়ে **(key, value)** জোড়া বের করে, যেমন (word, 1)।
- **Shuffle (ও sort):** **একই key-র** সব জোড়া একত্র করে একই reducer-এ পাঠানো হয়: (key, [v1, v2, …])।
- **Reduce:** প্রতিটি key-র value-গুলো মিলিয়ে ফল দেয়, যেমন যোগ করে → (word, count)।
- **Batch processing:** আগে থেকে জমা থাকা বড় dataset একটি job হিসেবে প্রক্রিয়া হয়, আর ফল আসে **পুরো job শেষ হওয়ার পর** (real-time নয়)।
- **Straggler:** যে task অন্যগুলোর চেয়ে অনেক ধীরে চলে (ধীর বা ব্যস্ত node); job শেষ হয় তখনই, যখন **সবচেয়ে ধীর task** শেষ হয়।
- **Speculative execution:** ধীর task-এর একটি **backup কপি** অলস/দ্রুত node-এ চালু করা; যে কপি আগে শেষ হয় সেটি নেওয়া হয়, অন্যটি বন্ধ করা হয়।
- **অন্য কৌশল:** LATE scheduler (যে task-এর বাকি সময় সবচেয়ে বেশি, দ্রুত node-এ তার backup), ধীর node-কে blacklist করা, heterogeneity-aware scheduling, কাজকে ছোট ছোট task-এ ভাগ করা।

### সূত্র
Job-এর সময় $= \max(\text{task-এর সময়})$; backup থাকলে ধীর task-এর সময় $= \min(\text{মূল},\ \text{backup শুরু} + \text{backup-এর সময়})$।

## 4.3 Data Center Network ও HDFS

### মূল ধারণা
- **Top-of-Rack (ToR) switch:** প্রতিটি rack-এর উপরে থাকা switch, যা rack-এর সব server যুক্ত করে এবং একটি **uplink** দিয়ে aggregation স্তরে যুক্ত করে।
- **Oversubscription ratio:** server-গুলোর মোট bandwidth ÷ uplink-এর bandwidth; 1:1 মানে oversubscription নেই (পূর্ণ bandwidth)।
- সব server একসাথে rack-এর বাইরে data পাঠালে প্রত্যেকে পায় **uplink ÷ server-এর সংখ্যা**।
- **HDFS (Hadoop Distributed File System):** বড় file-কে বড় বড় **block**-এ (default **128 MB**) ভাগ করে অনেক machine-এ রাখে।
- **Replication factor:** প্রতিটি block-এর কয়টি কপি থাকবে (default **3**), আলাদা machine/rack-এ রাখা হয়।
- **Fault tolerance:** $r$টি কপি $r$টি আলাদা machine-এ থাকলে যেকোনো $r - 1$টি machine নষ্ট হলেও data হারায় না; HDFS হারানো কপি আবার তৈরি করে।

### সূত্র
| রাশি | সূত্র |
|---|---|
| Oversubscription | $\dfrac{\text{server-সংখ্যা} \times \text{link speed}}{\text{uplink}}$ |
| Block | $\lceil \text{file-এর আকার} / \text{block-এর আকার} \rceil$ |
| Replica | block × replication factor |
| মোট (raw) storage | file-এর আকার × replication factor |
| কয়টি machine নষ্ট হতে পারে | replication factor − 1 |

## 🏁 Final-Check Checklist
- [ ] −45 → sign-magnitude 10101101, two's complement 11010011; 10110100 = −76, 01111111 = +127; সীমা −128 থেকে +127; sign bit কপি করে sign extension (1.1)
- [ ] 37 − 59 = 37 + (−59) = 11101010 = −22 (1.2)
- [ ] Overflow শুধু তখন, যখন একই চিহ্নের দুটি সংখ্যার যোগফল উল্টো চিহ্নের হয় (100 + 50-এ overflow) (1.2)
- [ ] যোগ/বিয়োগের hardware আঁকো: A, B, complementer, switch, adder, OF flag (1.2)
- [ ] 1011 × 1101-এর shift-and-add table = 10001111 (143) (1.3)
- [ ] Instruction-এর চারটি অংশ; X = (A + B) × C − D-এর 3/2/1/0-address program (3, 4, 5, 8টি instruction); 64টি opcode, 9-bit (512) ও 6-bit (64) address (2.1)
- [ ] Operation-এর ধরনের table; R1 = −3 দিয়ে ISZ loop: ADD A চলে 3 বার, শেষে R1 = 0 (2.2)
- [ ] User-visible বনাম user-invisible register; Z/N trace: SUB-এর পর R1 = 0, তাই Z = 1, N = 0 (2.3)
- [ ] Instruction cycle-এর state diagram; fetch-এর ধাপ PC → MAR → MBR → IR, PC = 301; indirect = 3টি access (3.1)
- [ ] Interrupt cycle: PC 450 সংরক্ষণ 2000-এ, handler-এর address PC-তে (3.1)
- [ ] ৬-stage pipeline table: 10 বনাম 30 cycle, speed-up 3; branch: target-এর FI cycle 8-এ, 4টি বাতিল, 4 cycle নষ্ট (3.2)
- [ ] Hazard: data → forwarding, control → prediction, structural → আলাদা memory (3.2)
- [ ] Exception বনাম interrupt; RISC বনাম CISC table (3.3)
- [ ] SaaS/PaaS/IaaS-এ কে কী সামলায়; hypervisor-এর চিত্র, Type 1; container বনাম VM (4.1)
- [ ] MapReduce word count (bird 3, cat 3, dog 2); straggler 40 → 22 মিনিট, সাশ্রয় 18 (4.2)
- [ ] ToR 4:1, 250 Mbps, 40 Gbps uplink; HDFS 8টি block, 24টি replica, 3 GB, 2টি machine (4.3)
