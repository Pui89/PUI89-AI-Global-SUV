## วัตถุประสงค์และขอบเขตหลักฐาน
ติดป้ายอันตรายบนถนนและสภาพพื้นผิวเพื่อแจ้งเตือนผู้ขับขี่ เอกสารนี้เป็น SPECIFIED ไม่ใช่หลักฐานทดสอบรถจริง

## งานหลัก
- `road_hazard`: pothole, debris, standing_water, flooded_road, road_edge, animal, pedestrian, vehicle, unknown
- `road_surface`: dry, wet, standing_water, flooded, gravel, damaged, unknown

## Metadata และกฎ
บันทึก source/licence, drive/route/session, เขตอำนาจ, กล้อง/เซนเซอร์และ origin, calibration, synchronization, timestamp, weather/light, road class และ uncertainty ห้ามกำหนดความลึกน้ำเป็นเซนติเมตรจากภาพ ต้องมีการวัดทางกายภาพ เครื่องมือ เวลา/ตำแหน่ง หน่วยและความไม่แน่นอน แยก drive/route ทั้งชุดไว้ใน split เดียว ลดข้อมูลใบหน้าและป้ายทะเบียนตามข้อกำหนด

## QC และความปลอดภัย
ตรวจ temporal consistency, calibration, class coverage, duplicate sequence, leakage และคุณภาพค่าความลึก AI เป็นเพียงคำแนะนำ ห้ามสั่ง steering, throttle หรือ braking และห้ามระบุว่าน้ำท่วมที่ไม่ทราบความลึกปลอดภัย