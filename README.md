# TCPTrack: Learning Tiny Clue-Prompted Vision Transformer for UAV Small Object Tracking

Official repository for the paper **"TCPTrack: Learning Tiny Clue-Prompted Vision Transformer for UAV Small Object Tracking"** (submitted to *IEEE Transactions on Circuits and Systems for Video Technology*).

- **Paper:** [Under Review]
- **Code:** [GitHub Repository](INSERT_CODE_LINK) *(Currently restricted; see the notice below)*
- **Raw Tracking Results of TCPTrack (Baidu Netdisk):** [Download Link](INSERT_TCPTRACK_BAIDU_LINK) (Extraction Code: `INSERT_CODE`)

---

## 📢 Notice on Source Code Availability

This research was conducted in collaboration with **Magna Electronics** and **Longmen Laboratory**, and both institutions jointly hold the intellectual property and software copyright of this work. Moreover, as the core algorithm code serves as a key deliverable of ongoing funded research projects (including the Major Science and Technology Projects of Longmen Laboratory and provincial-level research programs), it is subject to the intellectual property protection regulations of the collaborating institutions as well as the acceptance and achievement management requirements of the funding projects. Consequently, the complete source code cannot be directly released to the public at this stage.

To facilitate transparent verification and fair comparison by reviewers and fellow researchers, we have released the complete **raw tracking prediction files** (bounding-box coordinate sequences) of **TCPTrack** as well as those of representative comparative trackers across all evaluated benchmarks. We are also actively communicating with the relevant administrative departments to seek approval for open-sourcing the core inference code upon project acceptance.

---

## 📊 Raw Tracking Results

All raw prediction files follow the standard `[x, y, w, h]` per-frame `.txt` format. While the raw tracking prediction files of **TCPTrack** are provided via the Baidu Netdisk link at the top of this page, the raw results of representative comparative trackers evaluated under identical protocols are provided below.

### 1. Download Link (Comparative Trackers)
- **Raw Tracking Results of Comparative Trackers (Baidu Netdisk):** [Download Link](INSERT_COMPARATIVE_BAIDU_LINK) (Extraction Code: `INSERT_CODE`)

### 2. Directory Organization of Raw Results
After downloading and extracting the archives from Baidu Netdisk, the prediction files are organized as follows:

```text
tracking_results/
├── DTB70/
│   ├── TCPTrack/
│   │   ├── <sequence_1>.txt
│   │   └── ...
│   ├── OSTrack/
│   ├── SGLATrack/
│   └── ...
├── UAVDT/
├── UAV20L/
├── UAV123/
├── UAVTrack112/
└── LaTOT/
```

---

## 📁 Datasets

We evaluate TCPTrack across seven public UAV and small object tracking benchmarks:

1. **DTB70**: *Visual Object Tracking for Unmanned Aerial Vehicles: A Benchmark and New Motion Models* | [Official GitHub](https://github.com/flyers/drone-tracking)
2. **UAVDT**: *The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking* | [Project Page](https://sites.google.com/view/grli-uavdt/)
3. **UAV20L**: *A Benchmark and Simulator for UAV Tracking* | [Official Page](https://cemse.kaust.edu.sa/ivul/uav123)
4. **UAV123**: *A Benchmark and Simulator for UAV Tracking* | [Official Page](https://cemse.kaust.edu.sa/ivul/uav123)
5. **UAVTrack112** (112 sequences): *Onboard Real-Time Aerial Tracking with Efficient Siamese Anchor Proposal Network* | [Official GitHub](https://github.com/vision4robotics/UAVTrack112)
6. **UAV123@10fps** : *A Benchmark and Simulator for UAV Tracking* | [Official Page](https://cemse.kaust.edu.sa/ivul/uav123)
7. **LaTOT**: *Tiny Object Tracking: A Large-Scale Dataset and a Baseline* | [Official Link](INSERT_LATOT_LINK)
