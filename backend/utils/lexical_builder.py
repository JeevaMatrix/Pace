"""
==========================================================
File : lexical_builder.py

Purpose:
Builds Plane Lexical JSON descriptions.

Author : Jeevanandh R
Project : PACE
==========================================================
"""


def text_node(text):

    return {

        "type": "text",

        "text": text

    }


def paragraph(text):

    return {

        "type": "paragraph",

        "children": [

            text_node(text)

        ]

    }


def heading(text):

    return {

        "type": "heading",

        "tag": "h3",

        "children": [

            text_node(text)

        ]

    }


def bullet(items):

    return {

        "type": "list",

        "listType": "bullet",

        "children": [

            {

                "type": "listitem",

                "children": [

                    paragraph(item)

                ]

            }

            for item in items

        ]

    }


def build_plane_description(ticket):

    return {

        "root": {

            "type": "root",

            "children": [

                heading("📌 Story"),

                paragraph(ticket.summary),

                heading("📝 Description"),

                paragraph(ticket.description),

                heading("💼 Business Value"),

                paragraph(ticket.business_value),

                heading("👤 Recommended Assignee"),

                paragraph(ticket.assignee or "Unassigned"),

                heading("📈 Story Points"),

                paragraph(str(ticket.story_points)),

                heading("🏷 Labels"),

                bullet(ticket.labels),

                heading("✅ Acceptance Criteria"),

                bullet(ticket.acceptance_criteria)

            ]

        }

    }