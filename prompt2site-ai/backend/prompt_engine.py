def build_prompt(user_input):
    return f"""
You are a professional web designer AI.

Based on the user request: "{user_input}"

Return ONLY in JSON format:

{{
  "website_type": "",
  "color_palette": "",
  "sections": [
    {{
      "type": "hero",
      "heading": "",
      "subtext": ""
    }},
    {{
      "type": "about",
      "content": ""
    }},
    {{
      "type": "contact",
      "email": "",
      "phone": ""
    }}
  ]
}}
"""
