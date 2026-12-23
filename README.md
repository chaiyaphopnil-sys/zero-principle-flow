# หลักการศูนย์และรากฐานร่วมแห่งการไหล
## The Zero Principle and the Common Foundations of Flow

ไชยภพ นิลแพทย์ · ฉบับ 1.0 · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · ผลการทดลองในสภาพจำลอง · ยังไม่ผ่านการประเมินโดยผู้ทรงคุณวุฒิ

เมื่อน้ำสองฝั่งมีระดับเท่ากัน น้ำหยุดไหลได้ทั้งที่ท่อยังอยู่ แล้วกระแสไฟฟ้าจะเข้าใกล้ศูนย์ได้ไหมถ้าความต้านทานเพิ่มขึ้น?

[อ่านบทความภาษาไทย](Article-TH.md) • [ข้อมูล 1,503 จุด](flow.csv) • [โปรแกรมจำลอง](flow.py) • [ภาคผนวกแนวคิดต้นทาง](Appendix-TH.txt) • [ภาคผนวก ข บันทึก AI และตัวอย่างโค้ดที่ยังไม่ผ่านการทดสอบ](Appendix-B-AI-TH.txt)

![RC discharge simulation](flow.svg)

### Abstract
Can a flow approach zero while resistance increases? This conceptual preprint compares three idealized capacitor discharges starting at 1 V with a 1 F capacitor. Resistance starts at 1 ohm and changes at −0.15, 0 or +0.15 ohm per second. At five seconds the remaining voltages are 0.000097, 0.006738 and 0.023974 V respectively. The curves illustrate how a declining driving difference can limit current even when resistance is falling. Resistance was prescribed, so the model cannot establish erosion or memory. No physical device was measured. The manuscript proposes a repeated-cycle test for persistent changes. This work has not been peer reviewed.

### Reproduce the results
Run Python 3 with no third-party packages in a separate working directory.

    python flow.py > reproduced.csv

Each slope has 501 time points from 0 through 5 seconds. Columns give resistance slope (ohm/s), time (s), resistance (ohm), voltage (V), current (A), power (W), cumulative dissipated energy (J) and remaining stored energy (J). The final two columns sum to 0.5 J. Compare numerical values rather than file encoding. Do not extrapolate through zero resistance.

### Scope and attribution
The Thai appendix preserves original working notes including repetitions and speculative analogies. Use the article for corrected equations. The author proposed the conceptual framework. ChatGPT assisted with writing, mathematical formulation, code, execution and presentation. Please cite ไชยภพ นิลแพทย์, หลักการศูนย์และรากฐานร่วมแห่งการไหล, v1.0, CC BY 4.0, and indicate changes.

Keywords: RC discharge, variable resistance, dynamical systems, equilibrium, computational modelling, open science.

