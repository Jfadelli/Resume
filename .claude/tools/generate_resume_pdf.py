#!/usr/bin/env python
"""
Generate a beautiful PDF resume with headshot
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfgen import canvas
import os

# Colors
PRIMARY_COLOR = HexColor('#2C3E50')  # Dark blue-gray
SECONDARY_COLOR = HexColor('#34495E')  # Slightly lighter
ACCENT_COLOR = HexColor('#3498DB')  # Bright blue
TEXT_COLOR = HexColor('#2C3E50')
LIGHT_GRAY = HexColor('#ECF0F1')

def create_resume_pdf(output_path, headshot_path):
    """Create a beautiful resume PDF"""

    # Create the PDF
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.5*inch,
        leftMargin=0.5*inch,
        topMargin=0.5*inch,
        bottomMargin=0.5*inch
    )

    # Container for the 'Flowable' objects
    elements = []

    # Define styles
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=PRIMARY_COLOR,
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )

    contact_style = ParagraphStyle(
        'ContactStyle',
        parent=styles['Normal'],
        fontSize=10,
        textColor=SECONDARY_COLOR,
        alignment=TA_CENTER,
        spaceAfter=12
    )

    section_header_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=PRIMARY_COLOR,
        spaceAfter=8,
        spaceBefore=12,
        fontName='Helvetica-Bold',
        borderWidth=0,
        borderColor=ACCENT_COLOR,
        borderPadding=0,
        leftIndent=0,
    )

    subsection_style = ParagraphStyle(
        'Subsection',
        parent=styles['Heading3'],
        fontSize=11,
        textColor=TEXT_COLOR,
        spaceAfter=2,
        spaceBefore=6,
        fontName='Helvetica-Bold'
    )

    body_style = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontSize=10,
        textColor=TEXT_COLOR,
        spaceAfter=6,
        leading=14
    )

    bullet_style = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontSize=10,
        textColor=TEXT_COLOR,
        spaceAfter=3,
        leftIndent=15,
        bulletIndent=5,
        leading=13
    )

    # Header with headshot and name
    if os.path.exists(headshot_path):
        # Create header table with headshot and contact info
        headshot = Image(headshot_path, width=1.2*inch, height=1.2*inch)

        name_text = Paragraph("<b>JASON FADELLI</b>", title_style)
        contact_text = Paragraph(
            "Oceanside, CA 92056 | 760-405-3432 | jfadelli.jobs@gmail.com",
            contact_style
        )

        # Create header layout
        header_data = [
            [headshot, [[name_text], [contact_text]]]
        ]

        header_table = Table(header_data, colWidths=[1.5*inch, 5.5*inch])
        header_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (0, 0), 'CENTER'),
            ('VALIGN', (0, 0), (0, 0), 'MIDDLE'),
            ('ALIGN', (1, 0), (1, 0), 'LEFT'),
            ('VALIGN', (1, 0), (1, 0), 'MIDDLE'),
            ('LEFTPADDING', (1, 0), (1, 0), 20),
        ]))

        elements.append(header_table)
    else:
        # Fallback: just name and contact
        elements.append(Paragraph("<b>JASON FADELLI</b>", title_style))
        elements.append(Paragraph(
            "Oceanside, CA 92056 | 760-405-3432 | jfadelli.jobs@gmail.com",
            contact_style
        ))

    elements.append(Spacer(1, 0.1*inch))

    # Add horizontal line
    elements.append(Table([['']], colWidths=[7*inch], style=TableStyle([
        ('LINEBELOW', (0,0), (-1,-1), 2, ACCENT_COLOR),
        ('TOPPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
    ])))

    elements.append(Spacer(1, 0.15*inch))

    # Summary
    elements.append(Paragraph("<b>SUMMARY</b>", section_header_style))
    elements.append(Paragraph(
        "Entry-level IT professional with hands-on experience in Windows administration, "
        "hardware troubleshooting, and end-user support. Background in customer service and "
        "technical problem-solving across SOHO environments. Comfortable with scripting, "
        "virtualization, and diagnosing issues across operating systems and networks.",
        body_style
    ))

    elements.append(Spacer(1, 0.1*inch))

    # Technical Skills
    elements.append(Paragraph("<b>TECHNICAL SKILLS</b>", section_header_style))

    # Create paragraph style for skill labels
    skill_label_style = ParagraphStyle(
        'SkillLabel',
        parent=styles['Normal'],
        fontSize=10,
        textColor=TEXT_COLOR,
        fontName='Helvetica-Bold'
    )

    skill_value_style = ParagraphStyle(
        'SkillValue',
        parent=styles['Normal'],
        fontSize=10,
        textColor=TEXT_COLOR,
        fontName='Helvetica'
    )

    skills_data = [
        [Paragraph("Operating Systems:", skill_label_style), Paragraph("Windows 10/11, Linux (Debian, Red Hat), macOS", skill_value_style)],
        [Paragraph("Networking:", skill_label_style), Paragraph("TCP/IP, DNS, DHCP, local network troubleshooting, port forwarding", skill_value_style)],
        [Paragraph("Hardware:", skill_label_style), Paragraph("Desktop/laptop troubleshooting, peripheral setup, basic diagnostics", skill_value_style)],
        [Paragraph("Tools & Scripting:", skill_label_style), Paragraph("PowerShell, Bash, Python, Git, AutoHotkey", skill_value_style)],
        [Paragraph("Virtualization:", skill_label_style), Paragraph("Proxmox, Hyper-V, TrueNAS, RAID storage concepts", skill_value_style)],
        [Paragraph("Support Skills:", skill_label_style), Paragraph("End-user troubleshooting, documentation, ticket-based workflows, remote support", skill_value_style)],
    ]

    skills_table = Table(skills_data, colWidths=[1.8*inch, 5.2*inch])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))

    elements.append(skills_table)
    elements.append(Spacer(1, 0.1*inch))

    # Experience
    elements.append(Paragraph("<b>EXPERIENCE</b>", section_header_style))

    # IT Administrator
    elements.append(Paragraph("<b>IT Administrator (SOHO)</b>", subsection_style))
    elements.append(Paragraph(
        "<i>Commercial Real Estate Firm | 2015 – 2018</i>",
        body_style
    ))

    bullets = [
        "Deployed and maintained KWCSD commercial real estate website and office workstations",
        "Configured user accounts and maintained system performance across Windows environments",
        "Diagnosed software conflicts, startup issues, and hardware failures",
        "Created automated newsletters using JavaScript for client communication",
        "Provided technical support for users of internal referral application",
        "Documented recurring issues and solutions for knowledge retention",
        "Managed hardware upgrades and replacements for deprecated equipment",
        "Performed system updates, backups, and basic network maintenance"
    ]

    for bullet in bullets:
        elements.append(Paragraph(f"• {bullet}", bullet_style))

    elements.append(Spacer(1, 0.1*inch))

    # Bartender
    elements.append(Paragraph("<b>Bartender / Customer Service Specialist</b>", subsection_style))
    elements.append(Paragraph(
        "<i>Premier Coastal Steakhouses | 2010 – 2024</i>",
        body_style
    ))

    bullets = [
        "Delivered consistent customer service in high-pressure environments for 14+ years",
        "Communicated clearly with diverse clientele and resolved issues calmly under time constraints",
        "Trained new staff on procedures and service standards",
        "Demonstrated reliability, punctuality, and ownership of responsibilities"
    ]

    for bullet in bullets:
        elements.append(Paragraph(f"• {bullet}", bullet_style))

    elements.append(Spacer(1, 0.1*inch))

    # Projects & Labs
    elements.append(Paragraph("<b>PROJECTS &amp; LABS</b>", section_header_style))

    elements.append(Paragraph("<b>Home Lab: TrueNAS RAID &amp; Plex Media Server Deployment</b>", subsection_style))

    bullets = [
        "Deployed Proxmox hypervisor and provisioned TrueNAS virtual machine with RAID-backed storage",
        "Configured Plex Media Server and SABnzbd as isolated services with external network access",
        "Managed VM availability, storage redundancy, and troubleshooting across virtualization and networking layers",
        "Gained practical experience with RAID concepts, port forwarding, and service isolation"
    ]

    for bullet in bullets:
        elements.append(Paragraph(f"• {bullet}", bullet_style))

    elements.append(Paragraph("<i>Tools Used: Proxmox VE, TrueNAS, Plex, SABnzbd, RAID storage</i>", body_style))

    elements.append(Spacer(1, 0.1*inch))

    # Education & Certifications
    elements.append(Paragraph("<b>EDUCATION &amp; CERTIFICATIONS</b>", section_header_style))

    elements.append(Paragraph("<b>Computer Science Degree</b> – In Progress", body_style))
    elements.append(Paragraph("<b>Full Stack Web Development Bootcamp</b> – Completed", body_style))
    elements.append(Paragraph("<b>CompTIA Security+</b> – In Progress (expected completion within 60 days)", body_style))

    elements.append(Spacer(1, 0.1*inch))

    # Additional Information
    elements.append(Paragraph("<b>ADDITIONAL INFORMATION</b>", section_header_style))

    bullets = [
        "Comfortable working with unfamiliar systems and learning on the job",
        "Strong documentation habits and logical troubleshooting approach",
        "Seeking entry-level IT or MSP technician role with exposure to real systems and clear growth paths"
    ]

    for bullet in bullets:
        elements.append(Paragraph(f"• {bullet}", bullet_style))

    # Build PDF
    doc.build(elements)
    print(f"Resume PDF created successfully: {output_path}")

if __name__ == "__main__":
    headshot_path = r"C:\Users\Jason\projects\Resume\headshot.jfif"
    output_path = r"C:\Users\Jason\projects\Resume\Jason_Fadelli_Resume.pdf"

    create_resume_pdf(output_path, headshot_path)
