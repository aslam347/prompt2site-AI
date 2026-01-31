def load_component(name):
    with open(f"components/{name}.html", "r", encoding="utf-8") as f:
        return f.read()

def generate_website(data):
    html = "<html><head><title>AI Generated Site</title>"
    html += '<meta name="viewport" content="width=device-width, initial-scale=1">'
    html += '<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">'
    html += "</head><body>"

    for section in data["sections"]:
        if section["type"] == "hero":
            template = load_component("hero")
            html += template.replace("{{heading}}", section["heading"])\
                            .replace("{{subtext}}", section["subtext"])

        elif section["type"] == "about":
            template = load_component("about")
            html += template.replace("{{content}}", section["content"])

        elif section["type"] == "contact":
            template = load_component("contact")
            html += template.replace("{{email}}", section["email"])\
                            .replace("{{phone}}", section["phone"])

    html += load_component("footer")
    html += "</body></html>"

    return html
