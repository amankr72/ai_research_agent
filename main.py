from agent import run_agent
from docx import Document
from docx.shared import Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime
import re


def create_whitepaper(topic_brief, research):
    document = Document()

    # Title
    title = document.add_heading(
        "Research Whitepaper",
        level=0
    )
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    subtitle = document.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.add_run(topic_brief).bold = True

    document.add_paragraph(
        f"Generated: {datetime.now().strftime('%Y-%m-%d')}"
    )

    document.add_page_break()

    # Add research as structured sections
    sections = {
        "Introduction": None,
        "Whitepaper Outline": None,
        "Key Findings": None,
        "Sources": None,
        "Supporting Image": None,
    }

    current_section = None

    for line in research.splitlines():
        line = line.strip()

        if not line:
            continue

        normalized = line.upper().strip(": ")

        if "WHITEPAPER TITLE" in normalized:
            current_section = "title"
            continue

        if "INTRODUCTION" in normalized:
            current_section = "Introduction"
            document.add_heading("Introduction", level=1)
            continue

        if "OUTLINE" in normalized:
            current_section = "Whitepaper Outline"
            document.add_heading("Whitepaper Outline", level=1)
            continue

        if "KEY FINDINGS" in normalized:
            current_section = "Key Findings"
            document.add_heading("Key Findings", level=1)
            continue

        if "SOURCES" in normalized:
            current_section = "Sources"
            document.add_heading("Sources", level=1)
            continue

        if "SUPPORTING IMAGE" in normalized:
            current_section = "Supporting Image"
            document.add_heading("Supporting Image", level=1)
            continue

        if current_section == "title":
            document.add_heading(line, level=0)
            current_section = None
            continue

        if current_section == "Whitepaper Outline":
            if re.match(r"^(\d+[\.\)]|[-*])", line):
                document.add_paragraph(
                    line,
                    style="List Number"
                )
            else:
                document.add_paragraph(line)

        elif current_section == "Key Findings":
            document.add_paragraph(
                line,
                style="List Bullet"
            )

        elif current_section == "Sources":
            document.add_paragraph(
                line,
                style="List Bullet"
            )

        elif current_section == "Supporting Image":
            document.add_paragraph(
                line
            )

        else:
            document.add_paragraph(line)

    return document


if __name__ == "__main__":
    topic_brief = input(
        "Enter your whitepaper topic brief: "
    ).strip()

    if not topic_brief:
        print("A topic brief is required.")
        raise SystemExit(1)

    print("\nResearching topic...\n")

    research = run_agent(topic_brief)

    print("\nResearch completed.")

    document = create_whitepaper(
        topic_brief,
        research
    )

    output_file = "research_whitepaper.docx"

    document.save(output_file)

    print(
        f"\nWhitepaper created successfully: "
        f"{output_file}"
    )