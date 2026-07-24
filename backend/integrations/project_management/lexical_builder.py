"""
==========================================================
File : lexical_builder.py

Purpose:
Builds Plane Lexical JSON documents.

Converts TicketSchema into Plane's native
editor format.

Author : Jeevanandh R
Project : PACE
==========================================================
"""

import html as _html


class LexicalBuilder:

    # --------------------------------------------------
    # Text Node
    # --------------------------------------------------

    @staticmethod
    def text(value):

        return {

            "type": "text",

            "text": str(value)

        }

    # --------------------------------------------------
    # Heading
    # --------------------------------------------------

    @staticmethod
    def heading(text, level="h3"):

        return {

            "type": "heading",

            "tag": level,

            "children": [

                LexicalBuilder.text(text)

            ]

        }

    # --------------------------------------------------
    # Paragraph
    # --------------------------------------------------

    @staticmethod
    def paragraph(text):

        return {

            "type": "paragraph",

            "children": [

                LexicalBuilder.text(text)

            ]

        }

    # --------------------------------------------------
    # Bold Field
    # --------------------------------------------------

    @staticmethod
    def field(title, value):

        return {

            "type": "paragraph",

            "children": [

                {

                    "type": "text",

                    "text": f"{title}: ",

                    "format": 1

                },

                {

                    "type": "text",

                    "text": str(value)

                }

            ]

        }

    # --------------------------------------------------
    # Bullet List
    # --------------------------------------------------

    @staticmethod
    def bullet_list(items):

        return {

            "type": "list",

            "listType": "bullet",

            "children": [

                {

                    "type": "listitem",

                    "children": [

                        {

                            "type": "paragraph",

                            "children": [

                                LexicalBuilder.text(item)

                            ]

                        }

                    ]

                }

                for item in items

            ]

        }

    # --------------------------------------------------
    # Build Complete Document
    # --------------------------------------------------

    @staticmethod
    def build(ticket):

        return {

            "root": {

                "type": "root",

                "children": [

                    LexicalBuilder.heading(
                        f"📌 {ticket.summary}",
                        "h2"
                    ),

                    LexicalBuilder.field(
                        "👤 Assignee",
                        ticket.assignee
                    ),

                    LexicalBuilder.field(
                        "🔥 Priority",
                        ticket.priority.title()
                    ),

                    LexicalBuilder.field(
                        "📈 Story Points",
                        ticket.story_points
                    ),

                    LexicalBuilder.field(
                        "💼 Business Value",
                        ticket.business_value
                    ),

                    LexicalBuilder.heading(
                        "📝 Description"
                    ),

                    LexicalBuilder.paragraph(
                        ticket.description
                    ),

                    LexicalBuilder.heading(
                        "🏷 Labels"
                    ),

                    LexicalBuilder.bullet_list(
                        ticket.labels
                    ),

                    LexicalBuilder.heading(
                        "✅ Acceptance Criteria"
                    ),

                    LexicalBuilder.bullet_list(
                        ticket.acceptance_criteria
                    )

                ]

            }

        }

    # --------------------------------------------------
    # Build Complete Document (HTML — what Plane's public API
    # actually expects, under `description_html`)
    # --------------------------------------------------
    #
    # BUG FIX: create_ticket() used to send the Lexical JSON tree from
    # build() above straight into the `description` field. Plane's
    # public v1 API doesn't accept that format for creation — Lexical
    # JSON is Plane's internal editor representation, not something the
    # public API parses back into rich text. The result was a ticket
    # with a title and priority set correctly, but no visible
    # description, exactly as reported. Plane's documented field for
    # this is `description_html`, a plain HTML string.

    @staticmethod
    def _esc(value) -> str:
        return _html.escape(str(value), quote=False)

    @staticmethod
    def build_html(ticket) -> str:
        parts = [
            f"<h2>📌 {LexicalBuilder._esc(ticket.summary)}</h2>",
            f"<p><strong>👤 Assignee:</strong> {LexicalBuilder._esc(ticket.assignee)}</p>",
            f"<p><strong>🔥 Priority:</strong> {LexicalBuilder._esc(ticket.priority.title())}</p>",
            f"<p><strong>📈 Story Points:</strong> {LexicalBuilder._esc(ticket.story_points)}</p>",
            f"<p><strong>💼 Business Value:</strong> {LexicalBuilder._esc(ticket.business_value)}</p>",
            "<h3>📝 Description</h3>",
            f"<p>{LexicalBuilder._esc(ticket.description)}</p>",
        ]

        if ticket.labels:
            items = "".join(f"<li>{LexicalBuilder._esc(l)}</li>" for l in ticket.labels)
            parts.append(f"<h3>🏷 Labels</h3><ul>{items}</ul>")

        if ticket.acceptance_criteria:
            items = "".join(
                f"<li>{LexicalBuilder._esc(c)}</li>" for c in ticket.acceptance_criteria
            )
            parts.append(f"<h3>✅ Acceptance Criteria</h3><ul>{items}</ul>")

        return "".join(parts)