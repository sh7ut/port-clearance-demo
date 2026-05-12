"""Generate realistic sample shipping documents for the Smart Port Clearance demo."""

import os
import random
from datetime import date

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.pdfgen import canvas
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT


OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "samples")


# ---------------------------------------------------------------------------
# 1. Certificate of Origin — Indonesia (PDF with stamps look)
# ---------------------------------------------------------------------------
def create_certificate_of_origin():
    path = os.path.join(OUTPUT_DIR, "01_certificate_of_origin.pdf")
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4

    # Green border (ICC style)
    c.setStrokeColor(colors.HexColor("#2E7D32"))
    c.setLineWidth(4)
    c.rect(1.5 * cm, 1.5 * cm, w - 3 * cm, h - 3 * cm)
    c.setLineWidth(2)
    c.rect(1.8 * cm, 1.8 * cm, w - 3.6 * cm, h - 3.6 * cm)

    # Header
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(w / 2, h - 3 * cm, "CERTIFICATE OF ORIGIN")

    c.setFont("Helvetica", 10)
    c.drawCentredString(w / 2, h - 3.8 * cm, "Issued by the Indonesian Chamber of Commerce and Industry (KADIN)")
    c.drawCentredString(w / 2, h - 4.4 * cm, "Jl. Jend. Sudirman Kav. 44-46, Jakarta 10210, Indonesia")

    c.setFont("Helvetica-Bold", 11)
    c.drawCentredString(w / 2, h - 5.2 * cm, "Reference No: COO/JKT/2026/04521")

    # Fields
    y = h - 6.5 * cm
    fields = [
        ("1. Exporter (Name, Address)", "PT Sinar Mas Agro Resources and Technology Tbk\nPlaza BII Tower 2, 30th Floor\nJl. MH Thamrin No. 51, Jakarta 10350, Indonesia"),
        ("2. Consignee (Name, Address)", "Golden Agri Trading Pte Ltd\n28 Tanjong Pagar Road, Singapore 088450"),
        ("3. Means of Transport & Route", "Vessel: MV Pacific Fortune (IMO 9876543)\nPort of Loading: Tanjung Priok, Jakarta\nPort of Discharge: Singapore (PSA Terminal)"),
        ("4. Country of Origin", "Republic of Indonesia"),
        ("5. Country of Destination", "Republic of Singapore"),
    ]

    c.setFont("Helvetica", 9)
    for label, value in fields:
        c.setFont("Helvetica-Bold", 9)
        c.drawString(2.5 * cm, y, label)
        y -= 0.5 * cm
        c.setFont("Helvetica", 9)
        for line in value.split("\n"):
            c.drawString(3 * cm, y, line)
            y -= 0.4 * cm
        y -= 0.3 * cm

    # Cargo table header
    y -= 0.3 * cm
    c.setFont("Helvetica-Bold", 9)
    c.drawString(2.5 * cm, y, "6. Description of Goods")
    y -= 0.7 * cm

    # Table
    c.setFont("Helvetica-Bold", 8)
    headers = ["Item", "HS Code", "Description", "Quantity", "Net Weight"]
    x_positions = [2.5 * cm, 4 * cm, 6.5 * cm, 12 * cm, 15 * cm]
    for xp, hdr in zip(x_positions, headers):
        c.drawString(xp, y, hdr)
    y -= 0.1 * cm
    c.line(2.5 * cm, y, 18 * cm, y)
    y -= 0.5 * cm

    c.setFont("Helvetica", 8)
    c.drawString(2.5 * cm, y, "1")
    c.drawString(4 * cm, y, "1511.10.00")
    c.drawString(6.5 * cm, y, "Crude Palm Oil (CPO), bulk")
    c.drawString(12 * cm, y, "5,000 MT")
    c.drawString(15 * cm, y, "5,000,000 kg")
    y -= 0.5 * cm
    c.line(2.5 * cm, y, 18 * cm, y)

    # Declaration
    y -= 1 * cm
    c.setFont("Helvetica", 8)
    c.drawString(2.5 * cm, y, "The undersigned hereby declares that the above details and statements are correct,")
    y -= 0.4 * cm
    c.drawString(2.5 * cm, y, "that all the goods were produced or manufactured in Indonesia, and that they comply")
    y -= 0.4 * cm
    c.drawString(2.5 * cm, y, "with the origin requirements specified for those goods.")

    # Date and signature area
    y -= 1.2 * cm
    c.setFont("Helvetica-Bold", 9)
    c.drawString(2.5 * cm, y, "Date of Issue: 28 April 2026")
    c.drawString(11 * cm, y, "Place: Jakarta, Indonesia")

    # Stamp circle (simulated)
    y -= 2 * cm
    c.setStrokeColor(colors.HexColor("#1565C0"))
    c.setLineWidth(2)
    c.circle(5 * cm, y, 1.5 * cm)
    c.circle(5 * cm, y, 1.3 * cm)
    c.setFont("Helvetica-Bold", 6)
    c.setFillColor(colors.HexColor("#1565C0"))
    c.drawCentredString(5 * cm, y + 0.5 * cm, "KADIN INDONESIA")
    c.drawCentredString(5 * cm, y, "CHAMBER OF COMMERCE")
    c.drawCentredString(5 * cm, y - 0.5 * cm, "JAKARTA")
    c.setFont("Helvetica", 5)
    c.drawCentredString(5 * cm, y - 0.9 * cm, "CERTIFIED")

    # Second stamp
    c.setStrokeColor(colors.HexColor("#C62828"))
    c.circle(13 * cm, y, 1.2 * cm)
    c.setFillColor(colors.HexColor("#C62828"))
    c.setFont("Helvetica-Bold", 7)
    c.drawCentredString(13 * cm, y + 0.3 * cm, "APPROVED")
    c.setFont("Helvetica", 6)
    c.drawCentredString(13 * cm, y - 0.3 * cm, "28/04/2026")

    # Handwritten-style reference
    c.setFillColor(colors.HexColor("#1A237E"))
    c.setFont("Courier-Bold", 11)
    c.drawString(11 * cm, y + 1.5 * cm, "Ref: #04521-JKT")

    # Signature lines
    c.setFillColor(colors.black)
    c.setStrokeColor(colors.black)
    c.setLineWidth(0.5)
    y -= 1.8 * cm
    c.line(2.5 * cm, y, 7 * cm, y)
    c.line(11 * cm, y, 16 * cm, y)
    c.setFont("Helvetica", 7)
    c.drawString(2.5 * cm, y - 0.4 * cm, "Authorized Signatory — Exporter")
    c.drawString(11 * cm, y - 0.4 * cm, "Authorized Signatory — KADIN Jakarta")

    c.save()
    print(f"  Created: {path}")


# ---------------------------------------------------------------------------
# 2. Bill of Lading — Japan (PDF, mixed JP/EN)
# ---------------------------------------------------------------------------
def create_bill_of_lading():
    path = os.path.join(OUTPUT_DIR, "02_bill_of_lading.pdf")
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4

    # Header
    c.setFillColor(colors.HexColor("#0D47A1"))
    c.rect(0, h - 3.5 * cm, w, 3.5 * cm, fill=True)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 22)
    c.drawString(2 * cm, h - 2 * cm, "NYK LINE")
    c.setFont("Helvetica", 10)
    c.drawString(2 * cm, h - 2.8 * cm, "Nippon Yusen Kaisha — Bill of Lading")
    c.drawRightString(w - 2 * cm, h - 2 * cm, "ORIGINAL")

    # B/L Number
    c.setFillColor(colors.black)
    y = h - 4.5 * cm
    c.setFont("Helvetica-Bold", 12)
    c.drawString(2 * cm, y, "B/L No: NYKS-SGP-2026-08891")
    c.drawRightString(w - 2 * cm, y, "Date: 02 May 2026")

    # Two-column layout
    y -= 1.2 * cm
    left_x = 2 * cm
    right_x = 11 * cm
    col_w = 8 * cm

    def draw_field(x, y_pos, label, value, font_size=9):
        c.setFont("Helvetica-Bold", 7)
        c.setFillColor(colors.HexColor("#666666"))
        c.drawString(x, y_pos + 0.1 * cm, label)
        c.setFont("Helvetica", font_size)
        c.setFillColor(colors.black)
        lines = value.split("\n")
        for i, line in enumerate(lines):
            c.drawString(x, y_pos - 0.4 * cm - i * 0.4 * cm, line)
        return y_pos - 0.4 * cm - len(lines) * 0.4 * cm - 0.3 * cm

    y = draw_field(left_x, y, "SHIPPER /荷送人",
                   "Sony Semiconductor Solutions Corporation\nソニーセミコンダクタソリューションズ株式会社\n1-1 Josai, Kikuyo-machi, Kumamoto 869-1102, Japan")
    y_right = draw_field(right_x, h - 5.7 * cm, "CONSIGNEE / 荷受人",
                         "Samsung Electronics Singapore Pte Ltd\n3 Church Street, #26-01 Samsung Hub\nSingapore 049483")

    y = min(y, y_right)
    y -= 0.3 * cm
    draw_field(left_x, y, "NOTIFY PARTY",
               "Same as Consignee")
    y_right = draw_field(right_x, y, "ALSO NOTIFY",
                         "DHL Global Forwarding Singapore\n1 Changi South Lane, Singapore 486071")

    # Vessel info
    y -= 2.5 * cm
    c.setStrokeColor(colors.HexColor("#0D47A1"))
    c.setLineWidth(1)
    c.line(2 * cm, y + 0.3 * cm, w - 2 * cm, y + 0.3 * cm)

    vessel_fields = [
        ("VESSEL / 船名", "NYK VEGA"),
        ("IMO NUMBER", "9234567"),
        ("VOYAGE NO.", "026E"),
        ("PORT OF LOADING / 積港", "HAKATA, JAPAN"),
        ("PORT OF DISCHARGE / 揚港", "SINGAPORE (JURONG PORT)"),
    ]
    x_pos = 2 * cm
    for label, value in vessel_fields:
        c.setFont("Helvetica-Bold", 7)
        c.setFillColor(colors.HexColor("#666666"))
        c.drawString(x_pos, y - 0.2 * cm, label)
        c.setFont("Helvetica-Bold", 9)
        c.setFillColor(colors.black)
        c.drawString(x_pos, y - 0.7 * cm, value)
        x_pos += 3.5 * cm

    # Cargo table
    y -= 1.8 * cm
    c.line(2 * cm, y + 0.3 * cm, w - 2 * cm, y + 0.3 * cm)

    c.setFont("Helvetica-Bold", 8)
    c.setFillColor(colors.HexColor("#0D47A1"))
    c.drawString(2 * cm, y, "PARTICULARS OF GOODS / 貨物明細")
    c.setFillColor(colors.black)

    y -= 0.7 * cm
    c.setFont("Helvetica-Bold", 8)
    table_headers = [("Marks & Nos.", 2), ("No. of Pkgs", 6.5), ("Description", 9), ("Gross Weight", 14), ("Measurement", 17)]
    for hdr, xp in table_headers:
        c.drawString(xp * cm, y, hdr)
    y -= 0.3 * cm
    c.line(2 * cm, y, w - 2 * cm, y)

    y -= 0.5 * cm
    c.setFont("Helvetica", 8)
    c.drawString(2 * cm, y, "SONY-SGP")
    c.drawString(6.5 * cm, y, "200 CARTONS")
    c.drawString(9 * cm, y, "SEMICONDUCTOR WAFERS")
    c.drawString(14 * cm, y, "4,500 KGS")
    c.drawString(17 * cm, y, "12.0 CBM")
    y -= 0.4 * cm
    c.drawString(2 * cm, y, "NYKS-08891")
    c.drawString(9 * cm, y, "Silicon Wafers, 300mm diameter")
    y -= 0.4 * cm
    c.drawString(9 * cm, y, "HS Code: 3818.00.00")
    y -= 0.4 * cm
    c.drawString(9 * cm, y, "Temperature controlled: 20-25°C")
    y -= 0.4 * cm
    c.drawString(9 * cm, y, "FRAGILE — HANDLE WITH CARE")

    # Footer
    y -= 1.5 * cm
    c.line(2 * cm, y + 0.3 * cm, w - 2 * cm, y + 0.3 * cm)
    c.setFont("Helvetica", 7)
    c.drawString(2 * cm, y, "FREIGHT: PREPAID")
    c.drawString(8 * cm, y, "NUMBER OF ORIGINAL B/Ls: THREE (3)")
    c.drawString(14 * cm, y, "PLACE OF ISSUE: HAKATA, JAPAN")

    y -= 0.8 * cm
    c.setFont("Helvetica", 6)
    c.drawString(2 * cm, y, "SHIPPED ON BOARD in apparent good order and condition. One original Bill of Lading must be")
    y -= 0.3 * cm
    c.drawString(2 * cm, y, "surrendered duly endorsed in exchange for the goods or delivery order.")

    # Signature
    y -= 1.5 * cm
    c.setFont("Helvetica-Bold", 8)
    c.drawString(12 * cm, y, "For and on behalf of NYK LINE")
    c.line(12 * cm, y - 1 * cm, 18 * cm, y - 1 * cm)
    c.setFont("Helvetica", 7)
    c.drawString(12 * cm, y - 1.4 * cm, "As Agents for the Carrier")

    c.save()
    print(f"  Created: {path}")


# ---------------------------------------------------------------------------
# 3. Phytosanitary Certificate — Vietnam (Image, handwritten-style)
# ---------------------------------------------------------------------------
def create_phytosanitary_cert():
    path = os.path.join(OUTPUT_DIR, "03_phytosanitary_cert.jpg")
    img_w, img_h = 2480, 3508  # A4 at 300 DPI
    img = Image.new("RGB", (img_w, img_h), "#FFFDE7")
    draw = ImageDraw.Draw(img)

    # Use default font (can't guarantee system fonts)
    try:
        font_title = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 60)
        font_heading = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        font_normal = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
        font_small = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 26)
        font_hand = ImageFont.truetype("/System/Library/Fonts/Supplemental/Courier New.ttf", 36)
    except (OSError, IOError):
        font_title = ImageFont.load_default()
        font_heading = font_title
        font_normal = font_title
        font_small = font_title
        font_hand = font_title

    # Border
    draw.rectangle([60, 60, img_w - 60, img_h - 60], outline="#2E7D32", width=6)
    draw.rectangle([80, 80, img_w - 80, img_h - 80], outline="#2E7D32", width=3)

    # IPPC logo area
    y = 140
    draw.text((img_w // 2, y), "PHYTOSANITARY CERTIFICATE", fill="#2E7D32",
              font=font_title, anchor="mt")
    y += 80
    draw.text((img_w // 2, y), "GIẤY CHỨNG NHẬN KIỂM DỊCH THỰC VẬT", fill="#2E7D32",
              font=font_heading, anchor="mt")
    y += 60
    draw.text((img_w // 2, y), "Socialist Republic of Vietnam — Cộng hòa Xã hội chủ nghĩa Việt Nam",
              fill="#333333", font=font_small, anchor="mt")
    y += 40
    draw.text((img_w // 2, y), "Plant Protection Department — Cục Bảo vệ Thực vật",
              fill="#333333", font=font_small, anchor="mt")
    y += 40
    draw.text((img_w // 2, y), "Ministry of Agriculture and Rural Development (MARD)",
              fill="#333333", font=font_small, anchor="mt")

    # Certificate number
    y += 80
    draw.text((200, y), "Certificate No / Số chứng nhận:", fill="#333333", font=font_normal)
    draw.text((880, y), "VN-PP-2026-12345", fill="#1A237E", font=font_hand)  # "handwritten"

    # Fields
    y += 80
    fields = [
        ("I. Name and Address of Exporter / Tên và địa chỉ nhà xuất khẩu:",
         "Viet Delta Industrial Co., Ltd\n123 Nguyen Van Linh, District 7\nHo Chi Minh City, Vietnam"),
        ("II. Declared Name and Address of Consignee / Tên và địa chỉ người nhận:",
         "Olam International Ltd\n7 Straits View, #20-01 Marina One East Tower\nSingapore 018936"),
        ("III. Place of Origin / Nơi xuất xứ:",
         "Dak Lak Province, Central Highlands, Vietnam"),
        ("IV. Means of Conveyance / Phương tiện vận chuyển:",
         "Vessel: MV Haiphong Star (IMO 9345678)\nPort of Loading: Cat Lai, Ho Chi Minh City\nPort of Discharge: Singapore (Pasir Panjang Terminal)"),
        ("V. Point of Entry / Điểm nhập cảnh:",
         "Singapore"),
    ]

    for label, value in fields:
        y += 20
        draw.text((200, y), label, fill="#333333", font=font_small)
        y += 40
        for line in value.split("\n"):
            draw.text((240, y), line, fill="#1A237E", font=font_hand)
            y += 42

    # Cargo details
    y += 30
    draw.text((200, y), "VI. Description of Products / Mô tả sản phẩm:", fill="#333333", font=font_small)
    y += 50
    draw.text((240, y), "Robusta Coffee Beans (Green, Unroasted)", fill="#1A237E", font=font_hand)
    y += 45
    draw.text((240, y), "HS Code: 0901.11.00", fill="#1A237E", font=font_hand)
    y += 45
    draw.text((240, y), "Quantity: 500 bags (60kg each)", fill="#1A237E", font=font_hand)
    y += 45
    draw.text((240, y), "Net Weight: 30,000 kg", fill="#1A237E", font=font_hand)

    # Treatment
    y += 60
    draw.text((200, y), "VII. Disinfestation and/or Disinfection Treatment / Xử lý khử trùng:",
              fill="#333333", font=font_small)
    y += 50
    draw.text((240, y), "Treatment: Fumigation with Phosphine (PH3)", fill="#1A237E", font=font_hand)
    y += 45
    draw.text((240, y), "Duration: 72 hours     Dosage: 3g/m³", fill="#1A237E", font=font_hand)
    y += 45
    draw.text((240, y), "Date of Treatment: 28 April 2026", fill="#1A237E", font=font_hand)

    # Declaration
    y += 80
    draw.text((200, y),
              "This is to certify that the plants or plant products described herein have been",
              fill="#333333", font=font_small)
    y += 35
    draw.text((200, y),
              "inspected according to appropriate official procedures and are considered to be",
              fill="#333333", font=font_small)
    y += 35
    draw.text((200, y),
              "free from quarantine pests and practically free from other injurious pests.",
              fill="#333333", font=font_small)

    # Date and stamp area
    y += 80
    draw.text((200, y), "Date of Issue / Ngày cấp:", fill="#333333", font=font_normal)
    draw.text((700, y), "01 May 2026", fill="#1A237E", font=font_hand)

    draw.text((1400, y), "Place / Nơi cấp:", fill="#333333", font=font_normal)
    draw.text((1800, y), "Ho Chi Minh City", fill="#1A237E", font=font_hand)

    # Stamps (circles)
    stamp_y = y + 200
    # Green official stamp
    draw.ellipse([350, stamp_y - 140, 750, stamp_y + 140], outline="#2E7D32", width=5)
    draw.ellipse([380, stamp_y - 110, 720, stamp_y + 110], outline="#2E7D32", width=3)
    draw.text((550, stamp_y - 50), "CỤC BVTV", fill="#2E7D32", font=font_small, anchor="mm")
    draw.text((550, stamp_y), "VIETNAM", fill="#2E7D32", font=font_small, anchor="mm")
    draw.text((550, stamp_y + 50), "OFFICIAL", fill="#2E7D32", font=font_small, anchor="mm")

    # Red approval stamp
    draw.ellipse([1600, stamp_y - 110, 1950, stamp_y + 110], outline="#C62828", width=4)
    draw.text((1775, stamp_y - 25), "INSPECTED", fill="#C62828", font=font_small, anchor="mm")
    draw.text((1775, stamp_y + 25), "01/05/2026", fill="#C62828", font=font_small, anchor="mm")

    # Signature line
    draw.line([(1300, stamp_y + 140), (2200, stamp_y + 140)], fill="#333333", width=2)
    draw.text((1750, stamp_y + 155), "Authorized Officer", fill="#333333", font=font_small, anchor="mt")

    img.save(path, "JPEG", quality=92)
    print(f"  Created: {path}")


# ---------------------------------------------------------------------------
# 4. Dangerous Goods Declaration — South Korea (PDF form)
# ---------------------------------------------------------------------------
def create_dangerous_goods_declaration():
    path = os.path.join(OUTPUT_DIR, "04_dangerous_goods_decl.pdf")
    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4

    # Header
    c.setFillColor(colors.HexColor("#E65100"))
    c.rect(0, h - 2.5 * cm, w, 2.5 * cm, fill=True)
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(w / 2, h - 1.5 * cm, "IMO DANGEROUS GOODS DECLARATION")
    c.setFont("Helvetica", 9)
    c.drawCentredString(w / 2, h - 2.1 * cm, "위험물 신고서 — MULTIMODAL DANGEROUS GOODS FORM")

    c.setFillColor(colors.black)
    y = h - 3.5 * cm

    # Reference
    c.setFont("Helvetica-Bold", 9)
    c.drawString(2 * cm, y, "Declaration No / 신고번호:")
    c.setFont("Courier-Bold", 10)
    c.drawString(7 * cm, y, "KR-DG-2026-07823")
    c.setFont("Helvetica", 8)
    c.drawRightString(w - 2 * cm, y, "Date: 30 April 2026")

    # Form fields
    y -= 1 * cm

    def form_field(label, value, y_pos, label_kr=""):
        c.setStrokeColor(colors.HexColor("#CCCCCC"))
        c.setLineWidth(0.5)
        c.rect(2 * cm, y_pos - 0.8 * cm, w - 4 * cm, 1.2 * cm)
        c.setFont("Helvetica-Bold", 7)
        c.setFillColor(colors.HexColor("#666666"))
        full_label = f"{label} / {label_kr}" if label_kr else label
        c.drawString(2.2 * cm, y_pos + 0.15 * cm, full_label)
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.black)
        c.drawString(2.2 * cm, y_pos - 0.4 * cm, value)
        return y_pos - 1.3 * cm

    y = form_field("1. Shipper / Sender", "LG Chem Ltd, Yeosu Petrochemical Complex", y, "화주")
    y = form_field("   Address", "188 Hwachi-dong, Yeosu-si, Jeollanam-do 59698, South Korea (여수시 화치동)", y)
    y = form_field("2. Consignee", "BASF South East Asia Pte Ltd, 7 Temasek Boulevard, #35-01 Singapore 038987", y, "수하인")
    y = form_field("3. Transport Document No.", "B/L: HMM-SGP-2026-55432", y, "운송서류번호")
    y = form_field("4. Vessel / Flight", "HMM Oslo (IMO 9456789) — Voyage: 0426E", y, "선박/항공편")
    y = form_field("5. Port of Loading", "Gwangyang, South Korea / 광양항", y, "선적항")
    y = form_field("6. Port of Discharge", "Singapore (Jurong Island Terminal)", y, "양하항")

    # Dangerous goods table
    y -= 0.5 * cm
    c.setFont("Helvetica-Bold", 9)
    c.setFillColor(colors.HexColor("#E65100"))
    c.drawString(2 * cm, y, "DANGEROUS GOODS DETAILS / 위험물 상세정보")
    c.setFillColor(colors.black)

    y -= 0.6 * cm
    c.setStrokeColor(colors.HexColor("#E65100"))
    c.setLineWidth(1.5)
    c.line(2 * cm, y + 0.2 * cm, w - 2 * cm, y + 0.2 * cm)

    # Table headers
    y -= 0.3 * cm
    c.setFont("Helvetica-Bold", 7)
    headers = [
        (2, "UN No."), (3.8, "Proper Shipping Name"),
        (9, "Class"), (10.5, "Packing\nGroup"), (12, "Quantity"),
        (14, "Package\nType"), (16, "Net\nWeight"),
    ]
    for xp, hdr in headers:
        for i, line in enumerate(hdr.split("\n")):
            c.drawString(xp * cm, y - i * 0.3 * cm, line)

    y -= 0.8 * cm
    c.setLineWidth(0.5)
    c.setStrokeColor(colors.HexColor("#CCCCCC"))
    c.line(2 * cm, y + 0.1 * cm, w - 2 * cm, y + 0.1 * cm)

    # Data row
    y -= 0.3 * cm
    c.setFont("Helvetica", 8)
    data = [
        (2, "3480"), (3.8, "LITHIUM ION BATTERIES"),
        (9, "9"), (10.5, "II"), (12, "200 drums"),
        (14, "Steel drum"), (16, "20,000 kg"),
    ]
    for xp, val in data:
        c.drawString(xp * cm, y, val)

    y -= 0.5 * cm
    c.setFont("Helvetica", 7)
    c.drawString(3.8 * cm, y, "Lithium Hexafluorophosphate solution in organic solvent")
    y -= 0.4 * cm
    c.drawString(3.8 * cm, y, "Flash Point: 28°C    Marine Pollutant: NO")

    # Emergency info
    y -= 1 * cm
    c.setStrokeColor(colors.HexColor("#E65100"))
    c.setLineWidth(1)
    c.rect(2 * cm, y - 1.5 * cm, w - 4 * cm, 2 * cm)
    c.setFont("Helvetica-Bold", 8)
    c.drawString(2.3 * cm, y + 0.2 * cm, "EMERGENCY CONTACT / 비상 연락처")
    c.setFont("Helvetica", 9)
    c.drawString(2.3 * cm, y - 0.4 * cm, "LG Chem Emergency Response Center: +82-61-680-1114")
    c.drawString(2.3 * cm, y - 0.9 * cm, "24-hour CHEMTREC: +1-703-527-3887 (Contract No: CCN330245)")

    # Declaration
    y -= 2.5 * cm
    c.setFont("Helvetica", 7)
    c.drawString(2 * cm, y, "I hereby declare that the contents of this consignment are fully and accurately described above")
    y -= 0.3 * cm
    c.drawString(2 * cm, y, "by the proper shipping name(s) and are classified, packaged, marked and labelled/placarded,")
    y -= 0.3 * cm
    c.drawString(2 * cm, y, "and are in all respects in proper condition for transport according to applicable international")
    y -= 0.3 * cm
    c.drawString(2 * cm, y, "and national governmental regulations.")

    # Signature
    y -= 1.2 * cm
    c.setFont("Helvetica-Bold", 8)
    c.drawString(2 * cm, y, "Name / Title: Kim Jae-Hyun / Senior Logistics Manager, LG Chem")
    y -= 0.5 * cm
    c.drawString(2 * cm, y, "Date: 30 April 2026    Place: Yeosu, South Korea")
    c.line(12 * cm, y, 18 * cm, y)
    c.setFont("Helvetica", 7)
    c.drawString(12 * cm, y - 0.4 * cm, "Signature of Declarant")

    c.save()
    print(f"  Created: {path}")


# ---------------------------------------------------------------------------
# 5. Commercial Invoice — Germany (DOCX)
# ---------------------------------------------------------------------------
def create_commercial_invoice():
    path = os.path.join(OUTPUT_DIR, "05_commercial_invoice.docx")
    doc = Document()

    # Adjust margins
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)

    # Company header
    header = doc.add_paragraph()
    header.alignment = WD_ALIGN_PARAGRAPH.LEFT
    run = header.add_run("SIEMENS")
    run.font.size = Pt(28)
    run.font.color.rgb = RGBColor(0, 0x9C, 0x9B)
    run.bold = True

    # Address
    addr = doc.add_paragraph()
    addr.paragraph_format.space_after = Pt(4)
    addr.paragraph_format.space_before = Pt(0)
    run = addr.add_run(
        "Siemens AG — Siemens Energy\n"
        "Werner-von-Siemens-Straße 1\n"
        "91058 Erlangen, Deutschland\n"
        "Tel: +49 9131 17-0 | USt-IdNr: DE811145598"
    )
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(100, 100, 100)

    # Divider
    doc.add_paragraph("─" * 72).runs[0].font.size = Pt(6)

    # Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = title.add_run("COMMERCIAL INVOICE / HANDELSRECHNUNG")
    run.bold = True
    run.font.size = Pt(14)

    # Invoice details table (no border)
    details = doc.add_table(rows=4, cols=2)
    details.alignment = WD_TABLE_ALIGNMENT.LEFT
    detail_data = [
        ("Invoice No. / Rechnungsnr.:", "SI-2026-DE-44521"),
        ("Date / Datum:", "25 April 2026"),
        ("Currency / Währung:", "EUR"),
        ("Incoterms:", "CIF Singapore"),
    ]
    for i, (label, value) in enumerate(detail_data):
        cell_l = details.cell(i, 0)
        cell_l.text = label
        for p in cell_l.paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(9)
        cell_v = details.cell(i, 1)
        cell_v.text = value
        for p in cell_v.paragraphs:
            for r in p.runs:
                r.font.size = Pt(9)

    doc.add_paragraph()

    # Buyer / Seller
    parties = doc.add_table(rows=1, cols=2)
    parties.alignment = WD_TABLE_ALIGNMENT.LEFT

    seller_cell = parties.cell(0, 0)
    p = seller_cell.paragraphs[0]
    run = p.add_run("Seller / Verkäufer:\n")
    run.bold = True
    run.font.size = Pt(9)
    run = p.add_run(
        "Siemens AG — Siemens Energy\n"
        "Werner-von-Siemens-Straße 1\n"
        "91058 Erlangen, Deutschland"
    )
    run.font.size = Pt(9)

    buyer_cell = parties.cell(0, 1)
    p = buyer_cell.paragraphs[0]
    run = p.add_run("Buyer / Käufer:\n")
    run.bold = True
    run.font.size = Pt(9)
    run = p.add_run(
        "Keppel Infrastructure Pte Ltd\n"
        "1 HarbourFront Ave, #18-01 Keppel Bay Tower\n"
        "Singapore 098632"
    )
    run.font.size = Pt(9)

    doc.add_paragraph()

    # Shipping details
    ship_heading = doc.add_paragraph()
    run = ship_heading.add_run("Shipping Details / Versandangaben")
    run.bold = True
    run.font.size = Pt(10)

    ship_table = doc.add_table(rows=4, cols=2)
    ship_data = [
        ("Vessel / Schiff:", "MSC Gaia (IMO 9567890)"),
        ("Port of Loading / Verladehafen:", "Hamburg, Germany"),
        ("Port of Discharge / Entladehafen:", "Singapore (Tuas Terminal)"),
        ("Payment Terms / Zahlungsbedingungen:", "Net 60 days from B/L date"),
    ]
    for i, (label, value) in enumerate(ship_data):
        cell_l = ship_table.cell(i, 0)
        cell_l.text = label
        for p in cell_l.paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(9)
        cell_v = ship_table.cell(i, 1)
        cell_v.text = value
        for p in cell_v.paragraphs:
            for r in p.runs:
                r.font.size = Pt(9)

    doc.add_paragraph()

    # Line items table
    items_heading = doc.add_paragraph()
    run = items_heading.add_run("Line Items / Artikelpositionen")
    run.bold = True
    run.font.size = Pt(10)

    items_table = doc.add_table(rows=5, cols=5)
    items_table.style = "Table Grid"
    items_table.alignment = WD_TABLE_ALIGNMENT.LEFT

    # Headers
    headers = ["Item", "Description / Beschreibung", "HS Code", "Qty", "Amount (EUR)"]
    for i, hdr in enumerate(headers):
        cell = items_table.cell(0, i)
        cell.text = hdr
        for p in cell.paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(8)

    # Data
    items = [
        ("1", "Gas Turbine Control Module SGT-800\nGasturbinen-Steuerungsmodul", "8537.10.91", "2", "490,000.00"),
        ("2", "Spare Rotor Blade Set SGT-800\nErsatz-Rotorblättersatz", "8411.99.00", "10", "125,000.00"),
        ("3", "Installation Toolkit (Specialized)\nInstallations-Werkzeugsatz", "8207.19.10", "1", "8,200.00"),
    ]
    for row_idx, (item, desc, hs, qty, amt) in enumerate(items, 1):
        for col_idx, val in enumerate([item, desc, hs, qty, amt]):
            cell = items_table.cell(row_idx, col_idx)
            cell.text = val
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(8)

    # Total row
    total_cell = items_table.cell(4, 3)
    total_cell.text = "TOTAL"
    for p in total_cell.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(9)

    total_amt = items_table.cell(4, 4)
    total_amt.text = "EUR 623,200.00"
    for p in total_amt.paragraphs:
        for r in p.runs:
            r.bold = True
            r.font.size = Pt(9)

    doc.add_paragraph()

    # Total in words
    total_words = doc.add_paragraph()
    run = total_words.add_run(
        "Total Amount in Words: Six Hundred Twenty-Three Thousand Two Hundred Euro\n"
        "Gesamtbetrag in Worten: Sechshundertdreiundzwanzigtausendzweihundert Euro"
    )
    run.font.size = Pt(9)
    run.italic = True

    doc.add_paragraph()

    # Declaration
    decl = doc.add_paragraph()
    run = decl.add_run(
        "We hereby certify that this invoice is true and correct and that the goods are "
        "of German origin. / Wir bestätigen hiermit, dass diese Rechnung wahrheitsgemäß "
        "und korrekt ist und dass die Waren deutschen Ursprungs sind."
    )
    run.font.size = Pt(8)

    doc.add_paragraph()
    doc.add_paragraph()

    # Signature
    sig = doc.add_paragraph()
    sig.add_run("_" * 40 + "\n").font.size = Pt(9)
    run = sig.add_run("Hans-Werner Müller\nExport Manager / Exportleiter\nSiemens AG — Siemens Energy")
    run.font.size = Pt(9)

    doc.save(path)
    print(f"  Created: {path}")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print("Generating sample shipping documents...\n")
    create_certificate_of_origin()
    create_bill_of_lading()
    create_phytosanitary_cert()
    create_dangerous_goods_declaration()
    create_commercial_invoice()
    print("\nDone! 5 sample documents created in data/samples/")
