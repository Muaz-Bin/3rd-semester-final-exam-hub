## D24

| পরিস্থিতি | Model | Provider সামলায় | ব্যবহারকারী সামলায় |
|---|---|---|---|
| (a) Google Docs, Zoom | **SaaS** | সবকিছু: application, data storage, runtime, OS, server, network | শুধু app ব্যবহার আর নিজের বিষয়বস্তু (document, meeting) |
| (b) Firebase backend | **PaaS** | Server, OS, runtime, database service, scaling | Application-এর code ও data |
| (c) Amazon EC2 VM | **IaaS** | ভৌত hardware, network, storage, virtualization (hypervisor) | OS, middleware, software, application ও data |

## D25

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 206" font-family="system-ui, 'Noto Sans Bengali', 'Nirmala UI', sans-serif" font-size="12"><rect x="20" y="6" width="100" height="104" rx="8" fill="none" stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="5 3"/><text x="70" y="21" font-size="11" text-anchor="middle" fill="#1e3a8a">VM 1 (ল্যাব ১)</text><rect x="28" y="28" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="70.0" y="47.0" font-size="11" text-anchor="middle" fill="#101828">অ্যাপ্লিকেশন</text><rect x="28" y="68" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="70.0" y="87.0" font-size="11" text-anchor="middle" fill="#101828">Guest OS</text><rect x="130" y="6" width="100" height="104" rx="8" fill="none" stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="5 3"/><text x="180" y="21" font-size="11" text-anchor="middle" fill="#1e3a8a">VM 2 (ল্যাব ২)</text><rect x="138" y="28" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="47.0" font-size="11" text-anchor="middle" fill="#101828">অ্যাপ্লিকেশন</text><rect x="138" y="68" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="87.0" font-size="11" text-anchor="middle" fill="#101828">Guest OS</text><rect x="240" y="6" width="100" height="104" rx="8" fill="none" stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="5 3"/><text x="290" y="21" font-size="11" text-anchor="middle" fill="#1e3a8a">VM 3 (ল্যাব ৩)</text><rect x="248" y="28" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="290.0" y="47.0" font-size="11" text-anchor="middle" fill="#101828">অ্যাপ্লিকেশন</text><rect x="248" y="68" width="84" height="30" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="290.0" y="87.0" font-size="11" text-anchor="middle" fill="#101828">Guest OS</text><rect x="20" y="120" width="320" height="34" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="141.0" font-size="12" text-anchor="middle" fill="#101828" font-weight="bold">Hypervisor (Type 1)</text><rect x="20" y="164" width="320" height="34" rx="6" fill="#fef3c7" stroke="#92400e" stroke-width="1.5"/><text x="180.0" y="185.0" font-size="11" text-anchor="middle" fill="#101828">ভৌত hardware: CPU, RAM, disk, network</text></svg>
```
*চিত্র: একটি ভৌত server-এ তিনটি বিচ্ছিন্ন ল্যাব পরিবেশ (VM)।*

- **Hypervisor-এর কাজ:** VM তৈরি করে ও চালায়, **ভৌত CPU, memory, disk ও network তাদের মধ্যে ভাগ করে দেয়** এবং **তাদের বিচ্ছিন্ন রাখে**, ফলে এক ল্যাবে সমস্যা হলে অন্যগুলোর ক্ষতি হয় না।
- Data center-এ **Type 1 (bare-metal)**: কোনো host OS ছাড়াই সরাসরি hardware-এর উপর চলে, তাই **দ্রুত, নিরাপদ ও নির্ভরযোগ্য** (যেমন VMware ESXi, Xen, KVM, Hyper-V)।

## D26

**Container।** এগুলো কয়েক সেকেন্ডে চালু হয় এবং memory কম লাগে।

| | Container | Virtual machine |
|---|---|---|
| OS | **Host OS-এর kernel ভাগ করে** | প্রতিটি VM-এর **নিজস্ব guest OS** |
| চালু হতে সময় | **কয়েক সেকেন্ড (বা কম)** | কয়েক মিনিট (OS boot করতে হয়) |
| Memory/আকার | **MB**, তাই 50টি সহজেই চলে | প্রতিটি GB |

## D27

**Map** (প্রতিটি লাইন → (word, 1)):
- Line 1: (cat, 1), (dog, 1), (cat, 1)
- Line 2: (dog, 1), (bird, 1)
- Line 3: (cat, 1), (bird, 1), (bird, 1)

**Shuffle** (key অনুযায়ী একত্র): (bird, [1, 1, 1]), (cat, [1, 1, 1]), (dog, [1, 1])

**Reduce** (তালিকার যোগফল): **(bird, 3), (cat, 3), (dog, 2)** (মোট 8টি শব্দ)।

**Batch processing:** MapReduce **আগে থেকে জমা থাকা** বড় dataset একটি job হিসেবে প্রক্রিয়া করে; ফল আসে **পুরো job শেষ হওয়ার পর**, data আসার সাথে সাথে real-time-এ নয়।

## D28

**(a)** সবচেয়ে ধীর task শেষ হলে job শেষ হয়: $\max(10, 12, 11, 40) =$ **40 মিনিট**। ধীর task-টিকে বলে **straggler**।

**(b)** A-তে backup: শুরু 12-এ, শেষ $12 + 10 = 22$-এ। যে কপি আগে শেষ হয় সেটি নেওয়া হয়, অন্যটি বন্ধ হয়, তাই job শেষ হয় **22 মিনিটে**। **সাশ্রয় $= 40 - 22 = 18$ মিনিট।**

**(c)** যেকোনো একটি: **LATE scheduler** (যে task-এর বাকি সময় সবচেয়ে বেশি, শুধু দ্রুত node-এ তার backup), ধীর node-কে **blacklist** করা, heterogeneity-aware scheduling (দ্রুত node-কে বেশি কাজ), বা কাজকে ছোট ছোট task-এ ভাগ করা।

## D29

**(a)** Server-এর মোট bandwidth $= 40 \times 1 = 40$ Gbps; uplink $= 10$ Gbps। Oversubscription $= 40 : 10 =$ **4 : 1**।

**(b)** $10 \text{ Gbps} / 40 =$ **0.25 Gbps = 250 Mbps** প্রতি server।

**(c)** **40 Gbps**-এর uplink (যেমন 4 × 10 Gbps) দিলে **1 : 1** হয়, অর্থাৎ oversubscription থাকে না।

## D30

**(a)** Block $= 1024 / 128 =$ **8টি block**।

**(b)** Replica $= 8 \times 3 =$ **24টি block replica**।

**(c)** মোট storage $= 1024 \times 3 = 3072$ MB **= 3 GB**।

**(d)** **2টি machine।** প্রতিটি block-এর 3টি কপি 3টি আলাদা machine-এ থাকে, তাই যেকোনো 2টি machine নষ্ট হলেও **প্রতিটি block-এর অন্তত একটি কপি থেকে যায়** এবং file পড়া যায় (HDFS পরে হারানো কপি আবার তৈরি করে)। 3টি machine নষ্ট হলে, যে block-এর 3টি কপিই সেগুলোতে ছিল, সেটি হারিয়ে যেতে পারে।
