# PUI89 AI Global SUV — ทะเบียนสิทธิ์ Dataset และสื่อเชิงพาณิชย์ v1.0

**วันที่ทบทวน:** 30 พฤศจิกายน 2026  
**สถานะ:** ทะเบียนคัดกรองงานวิจัย ไม่ใช่คำแนะนำทางกฎหมาย ยังไม่มีการดาวน์โหลดข้อมูลหรือฝึกโมเดล

> ดาวน์โหลดฟรีไม่ได้แปลว่าได้รับอนุญาตให้ใช้ ต้องตรวจสิทธิ์ Dataset ภาพ/วิดีโอ Annotation Metadata Sensor Stream Code และ Pretrained Weights แยกกัน ห้ามดาวน์โหลด Scrape ฝึก ประเมิน แจกจ่าย หรือนำไปใช้ในผลิตภัณฑ์จนกว่าจะตรวจสอบสิทธิ์ของรายการนั้นและได้รับอนุมัติ

## 1. ข้อสรุปเพื่อการตัดสินใจ

- **ลำดับ 1 — Zenseact Open Dataset (ZOD), มีเงื่อนไข.** เว็บไซต์ทางการระบุ CC BY-SA 4.0 ซึ่งอนุญาตการใช้เชิงพาณิชย์และไม่ใช่เชิงพาณิชย์ มี Frames, Sequences 1,473 ชุด ชุดละ 20 วินาที และ Drives 29 ชุด ต้องขอสิทธิ์เข้าถึงก่อน เก็บประกาศและ Attribution ให้ครบ ZOD ระบุว่าไม่จัดทำเพื่อการใช้งานทางทหาร ต้องขอคำปรึกษากฎหมายเกี่ยวกับ ShareAlike ก่อนใช้กับ Pipeline กรรมสิทธิ์ Model Weights, Derivatives หรือการแจกจ่ายผลิตภัณฑ์ ห้ามสมมติว่า Weights อยู่ภายใต้หรือได้รับยกเว้นโดยอัตโนมัติ
- **ลำดับ 2 — Open Images V7, ตรวจสิทธิ์รายภาพเท่านั้น.** Google ระบุ Annotation เป็น CC BY 4.0 และภาพระบุ CC BY 2.0 แต่ไม่รับประกันสถานะใบอนุญาตของภาพแต่ละภาพ ใช้เฉพาะภาพที่ตรวจสอบแหล่งต้นฉบับ ผู้สร้าง และใบอนุญาตได้
- **แหล่งเสริม — Wikimedia Commons, ตรวจรายไฟล์.** แต่ละไฟล์มีใบอนุญาตและข้อกำหนดเครดิตต่างกัน ต้องตรวจสิทธิส่วนบุคคล เครื่องหมายการค้า และสิทธิของบุคคลที่สาม
- **ใช้เพื่อการตลาดเท่านั้น — Pexels และ Pixabay.** อาจอนุญาตการใช้งานเชิงพาณิชย์เชิงสร้างสรรค์ แต่ห้ามการเก็บ/ดึงข้อมูลอัตโนมัติที่ไม่ได้รับอนุญาต รวมถึงเพื่อ Machine Learning และจำกัดการคัดลอกจำนวนมาก ห้ามใช้ฝึก Fine-tune ตรวจสอบ หรือทำ Benchmark AI และหลีกเลี่ยงการแจกจ่ายไฟล์เดี่ยว
- **ยังไม่ผ่านสิทธิ์สำหรับ Commercial Training — nuScenes, BDD100K, WorldFloods, FloodNet, Mapillary Vistas, ACDC, KITTI และ Dataset วิชาการอื่น** เว้นแต่ได้รับใบอนุญาตเชิงพาณิชย์ที่ครอบคลุมเป็นลายลักษณ์อักษร
- **ช่องว่างข้อมูลน้ำท่วม:** การทบทวนนี้ยังไม่พบ Dataset ภาพ/วิดีโอถนนน้ำท่วมที่ใช้ฟรีและมีใบอนุญาตเชิงพาณิชย์ชัดเจน ห้ามใช้ข้อมูลวิจัยที่จำกัดสิทธิ์แทน หรือถือว่าใบอนุญาต Code ครอบคลุม Dataset

## 2. ทะเบียนสิทธิ์

| แหล่งข้อมูล | เนื้อหาที่เป็นประโยชน์ | สถานะสิทธิ์ที่เผยแพร่ | การตัดสินใจ PUI89 |
|---|---|---|---|
| [ZOD](https://zod.zenseact.com/) / [ใบอนุญาต](https://zod.zenseact.com/license/) | ฉากถนน Label วัตถุ/เลน/ป้าย/ถนนของรถ Sequence, LiDAR, Radar และข้อมูลนำทาง | เว็บไซต์ทางการระบุ CC BY-SA 4.0 อนุญาตเชิงพาณิชย์และไม่ใช่เชิงพาณิชย์ ต้องขอเข้าถึง เก็บประกาศสิทธิ์ และไม่จัดทำเพื่อการใช้งานทางทหาร | **ลำดับ 1 แบบมีเงื่อนไข.** ต้องได้รับอนุมัติจากผู้ใช้ก่อนขอเข้าถึง เก็บ Licence/Version/Attribution ขอคำปรึกษากฎหมายเรื่อง ShareAlike ก่อนรวมกับ Pipeline กรรมสิทธิ์หรือแจกจ่าย Weights/ผลิตภัณฑ์ |
| [Open Images V7](https://storage.googleapis.com/openimages/web/factsfigures_v7.html) | Object Detection/Classification จากภาพนิ่ง | Annotation CC BY 4.0; ภาพระบุ CC BY 2.0 แต่ Google ไม่รับประกันใบอนุญาตของภาพแต่ละภาพ | **ลำดับ 2 แบบมีเงื่อนไข.** ใช้เฉพาะภาพที่ตรวจสอบรายภาพ บันทึก Image ID, URL ต้นฉบับ, ผู้สร้าง, ใบอนุญาตและหลักฐาน ปฏิเสธแหล่งที่มาไม่ชัดเจน ไม่ใช่วิดีโอขับขี่ตามเวลา |
| [Wikimedia Commons](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/en) | ภาพ/วิดีโอถนน อากาศ รถ และน้ำท่วมเสริม | ใบอนุญาตและ Attribution แยกตามไฟล์ ต้องตรวจลิขสิทธิ์และสิทธิบุคคลที่สาม | **แหล่งเสริม.** ตรวจรายไฟล์ เลือก CC0/Public Domain หรือ CC BY ที่มีแหล่งชัดเจน ตรวจ CC BY-SA แยกต่างหาก ห้าม Scrape จำนวนมาก |
| [Pexels Terms](https://www.pexels.com/terms-of-service/) / [AI & ML FAQ](https://help.pexels.com/hc/en-us/articles/27292485713945-AI-and-ML-FAQ) | ภาพ/วิดีโอเว็บไซต์ Pitch Deck และสื่อประชาสัมพันธ์ | อนุญาตงานสร้างสรรค์เชิงพาณิชย์ภายใต้ข้อจำกัดและสิทธิบุคคลที่สาม ห้ามเก็บข้อมูลอัตโนมัติเพื่อ ML และห้ามคัดลอกจำนวนมากอย่างเป็นระบบโดยไม่ได้รับอนุญาต | **การตลาดเท่านั้น.** ห้าม Training/Fine-tuning/Validation/สร้าง Dataset ตรวจ Model/Property Release แบรนด์ โลโก้ และข้อห้ามแจกจ่ายไฟล์เดี่ยว |
| [Pixabay Terms](https://pixabay.com/service/terms/) / [Licence Summary](https://pixabay.com/service/license-summary/) | ภาพ/วิดีโอเว็บไซต์และงานนำเสนอ | อนุญาตเชิงพาณิชย์ภายใต้ข้อห้าม ห้าม Data Mining, Scraping, Automated Collection และคัดลอกจำนวนมากโดยไม่ได้รับอนุญาต | **การตลาดเท่านั้น.** ห้ามใช้เป็น AI Dataset ตรวจ Provenance และสิทธิบุคคลที่สามเป็นรายไฟล์ |
| [nuScenes](https://www.nuscenes.org/) | กล้องหลายตัว Radar/LiDAR, 3D และฉากขับขี่ตามเวลา | เว็บไซต์ระบุใช้ฟรีสำหรับ Non-commercial ต้องติดต่อขอ Commercial Licence | **พักไว้.** ห้ามฝึก/ประเมินเชิงพาณิชย์จนได้รับและอนุมัติใบอนุญาตเชิงพาณิชย์เป็นลายลักษณ์อักษร |
| [BDD100K Data Licence](https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst) | วิดีโอขับขี่ 100K คลิป ภาพ GPS/IMU และ Label | อนุญาตการศึกษา/วิจัย/ไม่แสวงหากำไร การใช้เชิงพาณิชย์จำกัดเฉพาะสมาชิกและบริษัทในเครือ BDD/BAIR ใบอนุญาต BSD ใน Repository ครอบคลุม Code ไม่ใช่ Data | **ตัดออก** เว้นแต่ PUI89 ได้รับสิทธิ์เชิงพาณิชย์เป็นลายลักษณ์อักษร |
| [WorldFloods](https://spaceml-org.github.io/ml4floods/content/worldfloods_dataset.html) | Satellite Flood Segmentation | ระบุ Dataset และ Pretrained Models เป็น Creative Commons แบบ Non-commercial | **ห้ามใช้ฝึกเชิงพาณิชย์** หากไม่มีสิทธิ์แยก |
| [FloodNet](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023WR036806) | ข้อมูลเซนเซอร์น้ำท่วมในเมือง | คำชี้แจง Data ระบุ Data, Hardware Design และ Software เป็น CC BY-NC-SA 4.0 | **ห้ามใช้ฝึกเชิงพาณิชย์** หากไม่มีสิทธิ์แยก |
| [Sen1Floods11 Repository](https://github.com/EOEPCA/Sen1Floods11-Dataset) | Satellite Flood Segmentation | Licence ของ Repository/Code ไม่ได้ยืนยันสิทธิ์ภาพและ Label เอกสารที่ตรวจยังไม่ยืนยันใบอนุญาต Dataset เชิงพาณิชย์ครบถ้วน | **พักไว้ — สิทธิ์ไม่ชัดเจน.** ต้องขอหนังสือยืนยันครอบคลุมภาพและ Label |
| [Mapillary Vistas](https://www.mapillary.com/dataset/vistas) | Street-scene Segmentation | ใบอนุญาต Dataset แต่ละรุ่นอาจมี Non-commercial/ShareAlike ห้ามสับสนกับสิทธิ์ภาพรายภาพบนแพลตฟอร์ม | **พักไว้/ตัดออก** จนกว่า Licence ของรุ่นนั้นจะอนุญาตเชิงพาณิชย์ชัดเจน |
| ACDC, KITTI และ Dataset วิชาการอื่น | สภาพอากาศเลวร้าย Depth, 3D และ Driving Benchmark | สิทธิ์แตกต่างตาม Dataset ส่วนประกอบและรุ่น | **ยังไม่อนุมัติ** จนตรวจเงื่อนไขข้อมูลทางการครบถ้วน |

## 3. การตีความใบอนุญาตและมาตรการคุ้มครอง

- CC BY โดยทั่วไปอนุญาตเชิงพาณิชย์เมื่อให้ Attribution และเก็บ Notice แต่ไม่ล้างสิทธิส่วนบุคคล ภาพลักษณ์ เครื่องหมายการค้า สิทธิบัตร หรือสิทธิบุคคลที่สาม
- CC BY-SA อนุญาตเชิงพาณิชย์ แต่ ShareAlike อาจใช้เมื่อเผยแพร่ Adapted Material การพิจารณาว่า Model, Weights, Dataset ที่แปลงแล้ว หรือ Output เป็น Adaptation หรือไม่ ขึ้นกับข้อเท็จจริงและกฎหมาย ต้องขอคำปรึกษาผู้เชี่ยวชาญก่อนกำหนดขอบเขตโมเดลกรรมสิทธิ์
- CC BY-NC และ CC BY-NC-SA ไม่ผ่านข้อกำหนด Commercial Use ของ PUI89 หากไม่มีใบอนุญาตแยก
- Code Repository Licence ไม่จำเป็นต้องครอบคลุมภาพ วิดีโอ Annotation Metadata Sensor Data หรือ Model Weights
- บันทึกวัตถุประสงค์ให้ชัดเจน: TRAIN, FINE-TUNE, VALIDATION, TEST, DEMO, MARKETING หรือ REDISTRIBUTION
- ประเทศต้นทาง ผู้อัปโหลด แหล่งต้นฉบับ หรือใบอนุญาตที่ไม่ทราบ ให้ระบุ UNKNOWN และตัดออกจาก Commercial Training จนตรวจสอบได้ ประเทศของ Platform หรือ Server ไม่ใช่หลักฐานประเทศต้นทางของทุกไฟล์
- ทะเบียนนี้เป็นเครื่องมือคัดกรองด้านวิศวกรรม ไม่ใช่ความเห็นทางกฎหมายหรือการรับประกันสิทธิ์

## 4. การจับคู่กับงานวิจัย SUV

| งานวิจัย | แหล่งที่ควรตรวจสอบ | ข้อจำกัด/หลักฐาน |
|---|---|---|
| ตรวจจับรถ คน จักรยาน และวัตถุทั่วไป | ZOD Frames; Open Images ที่ตรวจสิทธิ์แล้ว | ตรวจ Class Mapping, Label, สิทธิ์ และช่องว่างของข้อมูล |
| รับรู้ถนน เลน ป้าย และถนนของรถ | ZOD Frames/Sequences | Label ใน Sequence สำหรับงานที่ระบุเป็น Keyframe ไม่ใช่ Label ครบทุกเฟรม |
| Segmentation | ZOD ในส่วนที่มี Label; Commons ที่ตรวจสิทธิ์แล้วสำหรับงานเสริม | ตรวจ Mask และ Licence ห้ามใช้ Stock Media ที่ไม่มี Label เป็น Ground Truth |
| Tracking/Temporal Association | ZOD Sequences/Drives | ตรวจ Timestamp, Frame Rate, Synchronisation และ Label |
| 3D/Sensor Fusion | ข้อมูลหลายเซนเซอร์ ZOD | ตรวจ Calibration, Coordinate Frame และ Sensor Coverage |
| Surround/360° Awareness | LiDAR และ Sensor ที่มีใน ZOD เป็นองค์ประกอบวิจัย | ZOD ไม่ใช่ Dataset กล้องรอบคันเต็มรูปแบบ และไม่เทียบเท่ารูปแบบเซนเซอร์ SUV ที่เสนอ |
| Weather/Lighting/Visibility | ZOD และ Commons ที่ตรวจสิทธิ์แล้ว | ทำ Label สภาพแวดล้อมและรายงานผลแยกตามสภาพ |
| Motion Prediction/Risk Advisory | ZOD Sequences/Drives | กำหนด Event Label ก่อนกล่าวอ้างผล |
| ถนนน้ำท่วม/ความลึกน้ำ/กระแสน้ำ | ยังไม่พบ Dataset ฟรีที่ผ่านสิทธิ์เชิงพาณิชย์ครบถ้วนในการทบทวนนี้ | เป็นช่องว่างจัดหาสิทธิ์แยก ขอสิทธิ์เป็นลายลักษณ์อักษร จัดเก็บข้อมูลต้นฉบับพร้อม Release หรือสร้าง Synthetic Data แบบควบคุมและระบุชัด ห้ามใช้ WorldFloods/FloodNet/Sen1Floods11 เชิงพาณิชย์โดยไม่มีสิทธิ์ |
| Cabin Occupancy/Voice/Companion | แยก Workstream | ต้องตรวจ Dataset ความยินยอม ความเป็นส่วนตัว และสิทธิ์ใหม่ |

**ข้อจำกัด 360°:** ZOD สนับสนุนงานหลายเซนเซอร์และตามเวลา แต่ไม่ใช่หลักฐานว่าฝึกระบบ Perception 360° สำหรับรถผลิตจริงได้ครบจาก ZOD เพียงชุดเดียว ต้องเทียบเซนเซอร์ของรถที่เสนอและข้อมูลจริงทีละชนิด

## 5. ข้อมูล Provenance ที่ต้องบันทึกต่อไฟล์

- Asset ID, Dataset/Release Version และ Image/Video/Sequence ID
- หน้าแหล่งทางการและ URL ต้นฉบับโดยตรง
- ผู้สร้าง/ผู้อัปโหลดและแหล่งต้นฉบับ ไม่ใช่เฉพาะ Mirror
- ประเทศผู้สร้าง/แหล่งที่มา หรือหลักฐาน หากไม่ทราบให้ UNKNOWN
- Licence/Version/URL/วันที่ตรวจสอบ
- สิทธิ์แยกของภาพ/วิดีโอ Annotation Metadata Sensor Code และ Pretrained Weights
- วัตถุประสงค์และสถานะเชิงพาณิชย์: CLEARED, CONDITIONAL, NOT CLEARED, PROHIBITED หรือ UNKNOWN
- Attribution, ShareAlike/NC/ND และ Notice
- การตรวจบุคคล ป้ายทะเบียน ทรัพย์สิน เครื่องหมายการค้า และ Release
- วันที่ดาวน์โหลด Checksum ตำแหน่งไฟล์ ผู้ดูแล และเลขอ้างอิงอนุมัติ
- การแก้ไข Label, Dataset Split และข้อกำหนดเก็บ/ลบ

## 6. แนวทาง Train/Validation/Test

1. แบ่งตาม Drive/Sequence/Event ไม่สุ่มเฟรมติดกัน เฟรมคล้ายกันจาก Drive เดียวกันต้องอยู่ Split เดียวกัน
2. ทำ Manifest และ Checksum แบบมีเวอร์ชัน ห้าม Commit Raw Dataset ลง Git
3. ล็อก Test Split ขั้นสุดท้าย ห้ามใช้ปรับ Threshold หรือเลือก Model
4. บันทึก Dataset/Licence Version, Class Map, Preprocessing, Seed, Code Commit, Model/Dependency และ Hardware
5. รายงาน Metrics แยก Class/สภาพแวดล้อม ตัวอย่างความล้มเหลว และ Uncertainty Calibration
6. ใช้ External-domain Test เมื่อสิทธิ์อนุญาต ข้อมูลถนนยุโรปไม่ยืนยันสมรรถนะบนถนนไทย
7. แยก Synthetic กับ Real-world Test ห้ามอ้างผล Synthetic ว่าเป็น Field Validation

Metrics ที่แนะนำ: Detection mAP/Precision/Recall; Segmentation mIoU; Tracking HOTA/IDF1; Depth MAE/RMSE; 3D AP เฉพาะเมื่อมี 3D Label ถูกต้อง; Prediction ADE/FDE; Event Hazard Recall, False Warnings/Hour, Warning Lead Time, Calibration Error และ Latency

## 7. Workflow ต้นทุนต่ำ

**ChatGPT:** ค้นคว้าเงื่อนไขทางการ จัดตารางเปรียบเทียบ Class Map คู่มือ Annotation Script และแผนทดลอง วิเคราะห์รายงานที่ผู้ใช้ส่งให้ คำตอบ ChatGPT ไม่ใช่การอนุมัติทางกฎหมายหรือหลักฐานการดาวน์โหลด/ทดสอบ

**GitHub:** เก็บเอกสารสองภาษา Source Register, Manifest เฉพาะ Metadata, Licence Snapshot, Script, Config, Checksum และ Report ใช้ Feature Branch/PR ป้องกัน main ไม่เปิด Auto-merge ห้าม Commit สื่อมีลิขสิทธิ์ Raw Dataset Credentials หรือลิงก์ส่วนตัว

**คอมพิวเตอร์ในเครื่อง:** เริ่มจาก Sample ขนาดเล็กที่ผ่านสิทธิ์และ Preprocessing ที่ใช้ CPU ได้ ใช้ RTX 3050 Laptop เฉพาะเมื่อมีสภาพแวดล้อมเหมาะสมอยู่แล้วและผู้ใช้อนุมัติขั้นตอนติดตั้ง/รันที่แน่นอน ไม่มี Paid Cloud GPU, Metered API, บัญชีใหม่, Package Installation, Model Download หรือ Dataset Download หากไม่ได้รับอนุมัติ บันทึก Runtime/RAM/VRAM/Storage จริง ห้ามกล่าวอ้างผลก่อนทดลอง

## 8. ขั้นตอนถัดไป

1. ตรวจทะเบียนนี้และคง PR เป็น Draft ยังไม่ Merge
2. ตัดสินใจว่าจะขอสิทธิ์ ZOD หรือไม่ เอกสารนี้ไม่ได้ส่งคำขอแทนผู้ใช้
3. หากอนุมัติ ให้ขอ Access/Terms และเก็บ Licence Notice ฉบับที่ใช้ก่อนดาวน์โหลด
4. กำหนด ZOD Pilot ขนาดเล็กและทบทวนผล CC BY-SA ต่อ Artefact ก่อนฝึก
5. สร้าง Open Images Candidate Manifest เฉพาะภาพที่ตรวจสอบรายภาพ
6. แยก Pexels/Pixabay/Commons ไว้ในทะเบียน Creative Media ห้ามรวม Training Manifest เว้นแต่เงื่อนไขของไฟล์อนุญาตชัดเจน
7. จัดการข้อมูลถนนน้ำท่วมเป็น Workstream จัดหาสิทธิ์แยก ทะเบียนนี้ยังไม่อนุมัติ Dataset น้ำท่วมเชิงพาณิชย์ใด

## 9. แหล่งอ้างอิงทางการ

- ZOD: https://zod.zenseact.com/ | Licence: https://zod.zenseact.com/license/ | Access: https://zod.zenseact.com/download/ | Sequences: https://zod.zenseact.com/sequences/
- Open Images V7: https://storage.googleapis.com/openimages/web/factsfigures_v7.html
- CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/legalcode.en
- CC guidance for AI training: https://creativecommons.org/using-cc-licensed-works-for-ai-training-2/
- Wikimedia Commons: https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/en
- Pexels Terms: https://www.pexels.com/terms-of-service/ | AI/ML FAQ: https://help.pexels.com/hc/en-us/articles/27292485713945-AI-and-ML-FAQ
- Pixabay Terms: https://pixabay.com/service/terms/
- nuScenes: https://www.nuscenes.org/
- BDD100K: https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst
- WorldFloods: https://spaceml-org.github.io/ml4floods/content/worldfloods_dataset.html
- FloodNet: https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023WR036806

---
*PUI89 AI Global SUV — วันที่ทบทวน 30 พฤศจิกายน 2026*
