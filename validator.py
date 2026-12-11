from stack import Stack

VOID_TAGS = {
    "br",
    "hr",
    "img",
    "meta",
    "link",
    "input",
}

def validate_html(file_name):
    try:
        file = open(file_name, 'r', encoding = 'utf-8')
        content = file.read()
        file.close()

    except:
        print("could not open file.")
        return

    stack = Stack()
    doctype_found = False
    lines = content.splitlines()

    for line_number, line in enumerate(lines,start=1):
        parts = line.split("<")
        for part in parts[1:]:
            if ">" not in part:
                continue
            tag = "<" + part.split(">")[0] + ">"

            if tag.startswith("<!--"):
                continue

            if tag.lower().startswith("<!doctype"):
                doctype_found = True
                continue

            if tag.startswith("</"):
                tag_name = tag[2:-1].lower()

                if stack.is_empty():
                    print(f"Line {line_number}: Unexpected closing tag {tag}.")
                    return
                open_tag,open_line = stack.pop()

                if open_tag != tag_name:
                    print(f"Line {line_number}: Expected </{open_tag}>,found {tag}")
                    return
            else:
                tag_name = tag[1:-1].split()[0].lower()

                if tag_name in VOID_TAGS:
                    continue
                stack.push((tag_name,line_number))

    if not stack.is_empty():
        open_tag, open_line = stack.pop()
        print(f"Line {open_line}: Unclosed tag <{open_tag}>")
        return

    if not doctype_found:
        print("DOCTYPE declaration is missing.")
        return

    print("Valid HTML")            
           
