from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
)

from backend.utils.dashboard_stats import calculate_dashboard_stats


def add_page_number(canvas, doc):

    canvas.saveState()

    canvas.setFont("Helvetica", 9)

    canvas.setFillColor(colors.black)

    page = canvas.getPageNumber()

    canvas.drawRightString(
        560,
        50,
        f"Page {page}"
    )

    canvas.restoreState()


def generate_pdf_report(scans, filename):

    pdf = SimpleDocTemplate(
        filename,
        pagesize=(8.27 * inch, 11.69 * inch),
        leftMargin=35,
        rightMargin=35,
        topMargin=35,
        bottomMargin=35,
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "Title",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=27,
        leading=30,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1565C0"),
        spaceAfter=6,
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=12,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#555555"),
        spaceAfter=18,
    )

    report_style = ParagraphStyle(
        "Report",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=20,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#D32F2F"),
        spaceAfter=12,
    )

    section_style = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=15,
        textColor=colors.HexColor("#1565C0"),
        spaceBefore=12,
        spaceAfter=8,
    )

    body_style = ParagraphStyle(
    "Body",
    parent=styles["BodyText"],
    fontName="Helvetica",
    fontSize=11,
    leading=18,
    textColor=colors.black,
    spaceAfter=2,
)

    elements = []

    # =====================================================
    # HEADER
    # =====================================================

    elements.append(
        Paragraph(
            "Dynamic Bug Bounty Hunter",
            title_style,
        )
    )

    elements.append(
        Paragraph(
            "AI Powered Vulnerability Assessment Platform",
            subtitle_style,
        )
    )

    elements.append(
        HRFlowable(
            width="100%",
            thickness=2,
            color=colors.HexColor("#1565C0"),
        )
    )

    elements.append(Spacer(1, 12))

    elements.append(
        Paragraph(
            "SECURITY SCAN REPORT",
            report_style,
        )
    )

    generated = datetime.now().strftime("%d %B %Y   %I:%M %p")

    info = Table(
        [[
            f"Generated On : {generated}",
            "Status : Completed"
        ]],
        colWidths=[330,150]
    )

    info.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,-1),colors.HexColor("#F5F9FF")),
        ("BOX",(0,0),(-1,-1),1,colors.HexColor("#1565C0")),
        ("FONTNAME",(0,0),(-1,-1),"Helvetica"),
        ("FONTSIZE",(0,0),(-1,-1),10),
        ("BOTTOMPADDING",(0,0),(-1,-1),8),
        ("TOPPADDING",(0,0),(-1,-1),8),
        ("LEFTPADDING",(0,0),(-1,-1),10),
    ]))

    elements.append(info)

    elements.append(Spacer(1,15))

    elements.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#90CAF9"),
        )
    )

    elements.append(Spacer(1,12))
        # =====================================================
    # REPORT SUMMARY
    # =====================================================

    stats = calculate_dashboard_stats(scans)

    elements.append(
        Paragraph(
            "REPORT SUMMARY",
            section_style,
        )
    )

    elements.append(Spacer(1, 6))

    summary_data = [

        ["Total Scans", str(stats["total"])],
        ["Critical", str(stats["critical"])],
        ["High", str(stats["high"])],
        ["Medium", str(stats["medium"])],
        ["Low", str(stats["low"])],

    ]

    summary_table = Table(
        summary_data,
        colWidths=[170, 80]
    )

    summary_table.setStyle(TableStyle([

        ("FONTNAME", (0,0), (-1,-1), "Helvetica"),

        ("FONTSIZE", (0,0), (-1,-1), 11),

        ("BOTTOMPADDING", (0,0), (-1,-1), 6),

        ("TOPPADDING", (0,0), (-1,-1), 6),

        ("LEFTPADDING", (0,0), (-1,-1), 2),

        ("TEXTCOLOR", (0,0), (-1,-1), colors.black),

    ]))

    elements.append(summary_table)

    elements.append(Spacer(1,15))

    elements.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#90CAF9"),
        )
    )

    elements.append(Spacer(1,12))

    # =====================================================
    # SCAN DETAILS
    # =====================================================

    elements.append(
        Paragraph(
            "SCAN DETAILS",
            section_style,
        )
    )

    elements.append(Spacer(1,8))

    table_data = [[

        "ID",
        "Target",
        "Attack Type",
        "Risk",
        "Status"

    ]]

    for scan in scans:

        risk = scan.risk.split("\n")[0]

        table_data.append([

            str(scan.id),
            scan.target,
            scan.attack_type,
            risk,
            scan.status

        ])

    scan_table = Table(

        table_data,

        colWidths=[40,190,120,70,80]

    )

    scan_table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#1565C0")),

        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),

        ("FONTSIZE",(0,0),(-1,0),12),

        ("BACKGROUND",(0,1),(-1,-1),colors.white),

        ("ROWBACKGROUNDS",

            (0,1),

            (-1,-1),

            [

                colors.white,

                colors.HexColor("#F5F9FF")

            ]

        ),

        ("GRID",(0,0),(-1,-1),0.5,colors.grey),

        ("ALIGN",(0,0),(-1,-1),"CENTER"),

        ("VALIGN",(0,0),(-1,-1),"MIDDLE"),

        ("BOTTOMPADDING",(0,0),(-1,0),10),

        ("TOPPADDING",(0,0),(-1,0),10),

        ("BOTTOMPADDING",(0,1),(-1,-1),8),

        ("TOPPADDING",(0,1),(-1,-1),8),

    ]))

    elements.append(scan_table)

    elements.append(Spacer(1,15))

    elements.append(

        HRFlowable(

            width="100%",

            thickness=1,

            color=colors.HexColor("#90CAF9"),

        )

    )

    elements.append(Spacer(1,12))
           # =====================================================
    # AI ANALYSIS
    # =====================================================

    elements.append(
        Paragraph(
            "AI ANALYSIS",
            section_style,
        )
    )

    elements.append(Spacer(1, 4))

    for scan in scans:

        analysis = scan.analysis if scan.analysis else "No AI Analysis Available."

        analysis = (
            analysis.replace("**", "")
                    .replace("*", "")
                    .replace("\n", "<br/>")
        )

        analysis_box = Table(
            [[
                Paragraph(
                    analysis,
                    body_style,
                )
            ]],
            colWidths=[500],
        )

        analysis_box.setStyle(TableStyle([

            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EAF4FF")),

            ("BOX", (0, 0), (-1, -1), 1.2, colors.HexColor("#1565C0")),

            ("LEFTPADDING", (0, 0), (-1, -1), 10),

            ("RIGHTPADDING", (0, 0), (-1, -1), 10),

            ("TOPPADDING", (0, 0), (-1, -1), 5),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),

        ]))

        elements.append(analysis_box)

    elements.append(Spacer(1, 6))

    elements.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#90CAF9"),
        )
    )

    elements.append(Spacer(1, 6))
        # =====================================================
    # PATCH RECOMMENDATION
    # =====================================================

    elements.append(
        Paragraph(
            "PATCH RECOMMENDATION",
            section_style,
        )
    )

    elements.append(Spacer(1, 4))

    for scan in scans:

        patch = scan.patch if scan.patch else "No Patch Recommendation Available."

        patch = (
            patch.replace("**", "")
                 .replace("*", "")
                 .replace("\n", "<br/>")
        )

        patch_box = Table(
            [[
                Paragraph(
                    patch,
                    body_style,
                )
            ]],
            colWidths=[500],
        )

        patch_box.setStyle(TableStyle([

            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E8F5E9")),

            ("BOX", (0, 0), (-1, -1), 1.2, colors.HexColor("#2E7D32")),

            ("LEFTPADDING", (0, 0), (-1, -1), 10),

            ("RIGHTPADDING", (0, 0), (-1, -1), 10),

            ("TOPPADDING", (0, 0), (-1, -1), 5),

            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),

        ]))

        elements.append(patch_box)

    elements.append(Spacer(1, 6))

    elements.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.grey,
        )
    )

    elements.append(Spacer(1, 6))

    pdf.build(
        elements,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number,
    )