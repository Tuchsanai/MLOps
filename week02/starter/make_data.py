"""สร้างไฟล์ complaints.csv: คำร้องของลูกค้าร้านค้าออนไลน์ (ข้อมูลสมมติเพื่อการสอน)

ใช้:  python make_data.py
ผล:   ไฟล์ complaints.csv จำนวน 2,000 แถว ได้ไฟล์เหมือนกันทุกเครื่อง เพราะตั้ง seed ไว้

คอลัมน์
  order_value      มูลค่าคำสั่งซื้อ (บาท)
  days_late        จำนวนวันที่ส่งของช้า
  prev_complaints  จำนวนครั้งที่ลูกค้าคนนี้เคยร้องเรียน
  contact_count    จำนวนครั้งที่ติดต่อเข้ามาเรื่องนี้
  message_length   ความยาวข้อความ (ตัวอักษร)
  is_vip           ลูกค้า VIP หรือไม่ (1 = ใช่)
  refund_approved  อนุมัติคืนเงินแล้วหรือไม่ (เจ้าหน้าที่กรอกหลังจัดความเร่งด่วนแล้ว)
  urgent           คำตอบ: คำร้องนี้เร่งด่วนหรือไม่ (1 = เร่งด่วน)
"""
import numpy as np
import pandas as pd

N_ROWS = 2000
SEED = 2569


def make_complaints(n=N_ROWS, seed=SEED):
    rng = np.random.default_rng(seed)
    order_value = np.round(rng.lognormal(6.8, 0.9, n))
    days_late = rng.poisson(3.0, n)
    prev_complaints = rng.poisson(0.8, n)
    contact_count = 1 + rng.poisson(0.7, n)
    message_length = rng.integers(20, 1500, n)
    is_vip = rng.binomial(1, 0.12, n)

    score = -10.5 + 2.2 * (
        0.55 * days_late
        + 0.8 * prev_complaints
        + 0.7 * contact_count
        + 0.5 * (np.log(order_value) - 6.8)
        + 0.9 * is_vip
    ) + rng.normal(0, 0.2, n)
    urgent = (rng.random(n) < 1 / (1 + np.exp(-score))).astype(int)
    refund_approved = np.where(rng.random(n) < 0.96, urgent, 1 - urgent)

    return pd.DataFrame(
        {
            "order_value": order_value.astype(int),
            "days_late": days_late,
            "prev_complaints": prev_complaints,
            "contact_count": contact_count,
            "message_length": message_length,
            "is_vip": is_vip,
            "refund_approved": refund_approved,
            "urgent": urgent,
        }
    )


if __name__ == "__main__":
    df = make_complaints()
    df.to_csv("complaints.csv", index=False)
    print(f"saved complaints.csv  rows={len(df)}  urgent={df['urgent'].mean():.1%}")
